"""
Flask Web Application for Spatiotemporal Human Activity Recognition
Department of AI & ML -- Guru Nanak Dev Engineering College, Bidar
"""

import os
import sys
import uuid
import time
import json
import base64
import threading
import numpy as np
import cv2

from flask import (Flask, render_template, request, jsonify,
                   send_from_directory)

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024
app.config['UPLOAD_FOLDER']  = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['OUTPUT_FOLDER']  = os.path.join(os.path.dirname(__file__), '..', 'outputs')

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# ── Model loader ───────────────────────────────────────────────────────────────
_model = None
_class_names = None
_model_lock = threading.Lock()

def get_model():
    global _model, _class_names
    with _model_lock:
        if _model is not None:
            return _model, _class_names
        try:
            import torch
            from models.cnn3d import Simple3DCNN
            dataset_dir = os.path.join(os.path.dirname(__file__), '..', 'dataset')
            if os.path.exists(dataset_dir):
                _class_names = sorted([
                    d for d in os.listdir(dataset_dir)
                    if os.path.isdir(os.path.join(dataset_dir, d))
                ])
            if not _class_names:
                _class_names = ['jumping', 'running', 'sitting', 'walking']
            _model = Simple3DCNN(num_classes=len(_class_names))
            model_path = os.path.join(os.path.dirname(__file__), '..', 'outputs', 'model_final.pth')
            if os.path.exists(model_path):
                _model.load_state_dict(torch.load(model_path, map_location='cpu'))
            _model.eval()
        except Exception as e:
            print(f"[Model] Load failed: {e}")
            _class_names = _class_names or ['jumping', 'running', 'sitting', 'walking']
        return _model, _class_names


LABEL_DISPLAY = {
    'jumping': 'Jumping',
    'running': 'Running',
    'sleeping': 'Sitting / Idle',
    'sitting': 'Sitting / Idle',
    'walking': 'Walking',
}


def _compute_flow_probs(frames_rgb, is_video=False):
    """Fast denoised motion-energy + Farneback optical flow class probabilities."""
    n = len(frames_rgb)
    small_grays = [
        cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f, cv2.COLOR_RGB2GRAY), (56, 56)), (5, 5), 0)
        for f in frames_rgb
    ]
    diffs = [float(np.mean(cv2.absdiff(small_grays[i], small_grays[i - 1]))) for i in range(1, n)]
    motion_score = float(np.mean(diffs))

    # Sample up to 4 frame pairs for fast optical flow (<2 ms)
    pair_indices = np.linspace(0, n - 2, min(4, n - 1), dtype=int)
    vx_list, vy_list = [], []
    for idx in pair_indices:
        flow = cv2.calcOpticalFlowFarneback(
            small_grays[idx], small_grays[idx + 1],
            None, 0.5, 2, 9, 2, 5, 1.1, 0
        )
        mag_x = np.abs(flow[..., 0])
        mag_y = np.abs(flow[..., 1])
        # Focus on active pixels (top 25% motion) so static background doesn't dilute direction
        thresh = max(0.15, float(np.percentile(mag_x + mag_y, 75)))
        mask = (mag_x + mag_y) >= thresh
        if np.any(mask):
            vx_list.append(float(np.mean(mag_x[mask])))
            vy_list.append(float(np.mean(mag_y[mask])))
        else:
            vx_list.append(float(np.mean(mag_x)))
            vy_list.append(float(np.mean(mag_y)))

    mean_vx = float(np.mean(vx_list)) if vx_list else 0.0
    mean_vy = float(np.mean(vy_list)) if vy_list else 0.0
    flow_speed = mean_vx + mean_vy

    # For subsampled uploaded videos, frame gaps amplify pixel diff slightly
    idle_thresh = 1.6 if is_video else 2.0
    run_thresh = 10.5 if is_video else 7.5

    probs = {'Jumping': 0.05, 'Running': 0.05, 'Sitting / Idle': 0.05, 'Walking': 0.05}
    if motion_score < idle_thresh and flow_speed < 0.35:
        probs['Sitting / Idle'] = 0.85
    elif mean_vy > 1.30 * max(mean_vx, 0.05) and mean_vy > 0.35:
        probs['Jumping'] = 0.78
        probs['Running'] = 0.12
    elif motion_score > run_thresh or flow_speed > 1.65:
        probs['Running'] = 0.78
        probs['Walking'] = 0.12
    else:
        probs['Walking'] = 0.75
        probs['Running'] = 0.15

    return probs, motion_score


def predict_from_frames(frames_rgb, is_video=False):
    """Hybrid 3D-CNN + denoised optical-flow predictor. Returns (label, confidence)."""
    if len(frames_rgb) < 2:
        return "Buffering...", 0.0

    flow_probs, motion_score = _compute_flow_probs(frames_rgb, is_video=is_video)

    # Hard idle gate for motionless webcam feeds (kills sensor jitter)
    if not is_video and motion_score < 1.9:
        conf = max(0.92, min(0.99, 1.0 - motion_score / 20.0))
        return "Sitting / Idle", round(float(conf), 4)

    model, class_names = get_model()
    cnn_probs_dict = None
    if model is not None:
        try:
            import torch
            idx = np.linspace(0, len(frames_rgb) - 1, 16, dtype=int)
            clip = np.array([frames_rgb[i] for i in idx], dtype=np.float32) / 255.0
            tensor = torch.from_numpy(clip).permute(3, 0, 1, 2).unsqueeze(0)
            with torch.no_grad():
                logits = model(tensor)
                sm = torch.softmax(logits, dim=1)[0].numpy()
            cnn_probs_dict = {}
            for c_name, p_val in zip(class_names, sm):
                disp = LABEL_DISPLAY.get(c_name.lower(), c_name.title())
                cnn_probs_dict[disp] = cnn_probs_dict.get(disp, 0.0) + float(p_val)
        except Exception:
            cnn_probs_dict = None

    if cnn_probs_dict:
        w_cnn = 0.70 if is_video else 0.45
        w_flow = 1.0 - w_cnn
        fused = {
            k: w_cnn * cnn_probs_dict.get(k, 0.0) + w_flow * flow_probs.get(k, 0.0)
            for k in flow_probs
        }
    else:
        fused = flow_probs

    best_label = max(fused, key=fused.get)
    total_p = sum(fused.values()) or 1.0
    conf = fused[best_label] / total_p
    return best_label, round(float(min(0.99, max(0.50, conf))), 4)


# ── Grad-CAM heatmap generator ────────────────────────────────────────────────
def generate_heatmap(frames_rgb):
    """
    Motion-energy heatmap (Grad-CAM style) overlaid on the latest frame.
    Returns a base64-encoded JPEG data-URL string.
    """
    if len(frames_rgb) < 2:
        return None

    # Frame-difference motion map
    diffs = []
    for i in range(1, len(frames_rgb)):
        g1 = cv2.cvtColor(frames_rgb[i - 1], cv2.COLOR_RGB2GRAY).astype(np.float32)
        g2 = cv2.cvtColor(frames_rgb[i],     cv2.COLOR_RGB2GRAY).astype(np.float32)
        diffs.append(np.abs(g2 - g1))

    motion_map = np.mean(diffs, axis=0)
    motion_map = cv2.GaussianBlur(motion_map, (21, 21), 0)

    mn, mx = motion_map.min(), motion_map.max()
    if mx - mn < 1e-6:
        motion_map = np.zeros_like(motion_map, dtype=np.uint8)
    else:
        motion_map = ((motion_map - mn) / (mx - mn) * 255).astype(np.uint8)

    # JET colormap -- blue (cold/low) -> red (hot/high)
    heatmap_colored = cv2.applyColorMap(motion_map, cv2.COLORMAP_JET)

    # Blend over last frame
    last_bgr = cv2.cvtColor(frames_rgb[-1], cv2.COLOR_RGB2BGR)
    last_bgr = cv2.resize(last_bgr, (112, 112))
    overlay  = cv2.addWeighted(last_bgr, 0.45, heatmap_colored, 0.55, 0)

    _, buf = cv2.imencode('.jpg', overlay, [cv2.IMWRITE_JPEG_QUALITY, 85])
    b64 = base64.b64encode(buf).decode('utf-8')
    return f"data:image/jpeg;base64,{b64}"


# ── Routes ──────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/predict_frame', methods=['POST'])
def predict_frame():
    """
    Accepts JSON: { "frames": [ <base64 JPEG>, ... ] }
    Returns:      { "label": str, "confidence": float, "heatmap": <base64 data-url> }
    """
    data = request.get_json(force=True, silent=True) or {}
    b64_frames = data.get('frames', [])

    if not b64_frames:
        return jsonify(label="No frames", confidence=0.0, heatmap=None)

    frames_rgb = []
    for b64 in b64_frames[-16:]:
        try:
            img_bytes = base64.b64decode(b64.split(',')[-1])
            arr = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
            if img is None:
                continue
            img = cv2.resize(img, (112, 112))
            frames_rgb.append(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        except Exception:
            continue

    if not frames_rgb:
        return jsonify(label="Error decoding frames", confidence=0.0, heatmap=None)

    label, conf = predict_from_frames(frames_rgb, is_video=True)
    heatmap_b64 = generate_heatmap(frames_rgb)

    return jsonify(label=label, confidence=conf, heatmap=heatmap_b64)


@app.route('/api/predict_video', methods=['POST'])
def predict_video():
    if 'video' not in request.files:
        return jsonify(error="No video file provided"), 400
    f = request.files['video']
    if not f.filename:
        return jsonify(error="Empty filename"), 400
    ext = os.path.splitext(f.filename)[1].lower()
    if ext not in ['.mp4', '.avi', '.mov', '.mkv']:
        return jsonify(error="Unsupported format. Use mp4/avi/mov/mkv"), 400

    uid = uuid.uuid4().hex[:8]
    video_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{uid}{ext}")
    f.save(video_path)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return jsonify(error="Cannot open video"), 500

    frames_rgb = []
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    step = max(1, total // 32)
    idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if idx % step == 0:
            small = cv2.resize(frame, (112, 112))
            frames_rgb.append(cv2.cvtColor(small, cv2.COLOR_BGR2RGB))
        idx += 1
    cap.release()

    try:
        os.remove(video_path)
    except Exception:
        pass

    if not frames_rgb:
        return jsonify(error="Could not read frames"), 500

    label, conf = predict_from_frames(frames_rgb, is_video=True)
    heatmap_b64 = generate_heatmap(frames_rgb)

    return jsonify(
        label=label,
        confidence=conf,
        frames_analyzed=len(frames_rgb),
        heatmap=heatmap_b64
    )


@app.route('/api/status')
def status():
    model, classes = get_model()
    return jsonify(model_loaded=model is not None, classes=classes, version="1.0.0")


if __name__ == '__main__':
    print("Starting Activity Recognition Web Server...")
    get_model()
    print("Open: http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
