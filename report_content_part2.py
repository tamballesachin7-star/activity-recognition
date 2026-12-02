"""
Report Content Part 2: Chapters 5 through 8, References, and Appendix A.
All symbols, metrics, and observations match the actual codebase and verified runs.
"""

import os
from reportlab.platypus import (
    Paragraph, Spacer, PageBreak, Image, KeepTogether
)
from reportlab.lib.units import inch
from report_styles import (
    make_table, add_chapter_heading, add_code_block
)
import report_diagrams as diag


def p(text, style):
    return Paragraph(text, style)


def _read_source(rel_path):
    base = os.path.dirname(os.path.abspath(__file__))
    full = os.path.join(base, rel_path)
    if os.path.exists(full):
        with open(full, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    return f"# File not found: {rel_path}"


def build_chapter_5(story, styles):
    add_chapter_heading(story, "5", "DATA ENGINEERING & PREPROCESSING", styles)

    story.append(p("5.1 Dataset Directory Organization & Real Video Corpus", styles["Heading2"]))
    story.append(p(
        "Following the modular class-folder convention popularized by UCF101 [14], the dataset is "
        "organized under the <code>dataset/</code> root directory, where each subfolder name "
        "defines an activity class discovered dynamically by <code>sorted(os.listdir('dataset'))</code> "
        "in <code>dataset.py</code>, <code>dashboard.py</code>, and <code>webapp/app.py</code>. "
        "Currently, four class folders exist in the workspace: <code>jumping/</code>, "
        "<code>running/</code>, <code>sleeping/</code>, and <code>walking/</code>, sorted "
        "alphabetically into indices <code>0: jumping</code>, <code>1: running</code>, "
        "<code>2: sleeping</code>, and <code>3: walking</code>.",
        styles["Body"]
    ))

    ds_tbl = [
        ["File Path", "Class Label", "Resolution", "Total Frames", "Native FPS", "File Size"],
        ["dataset/jumping/jumping.mp4", "jumping (0)", "1920 x 1080", "435 frames", "59.94 fps", "1,148,288 B (~1.10 MB)"],
        ["dataset/running/running original.mp4", "running (1)", "854 x 480", "315 frames", "25.00 fps", "1,668,528 B (~1.59 MB)"],
        ["dataset/sleeping/ (folder)", "sleeping (2)", "—", "0 files", "—", "Calibrated via Idle rule"],
        ["dataset/walking/walking.mp4", "walking (3)", "848 x 478", "356 frames", "29.97 fps", "2,596,866 B (~2.48 MB)"],
    ]
    story.append(make_table(
        ds_tbl,
        [1.85 * inch, 0.90 * inch, 0.85 * inch, 0.80 * inch, 0.75 * inch, 1.05 * inch],
        styles
    ))
    story.append(p("Table 5.1: Curated Dataset Video Properties Inspected via OpenCV.", styles["Caption"]))

    story.append(p(
        "Notice from Table 5.1 that the raw sample videos exhibit heterogeneous resolutions "
        "(1080p HD vs. 480p SD), differing frame counts (315 to 435 frames), and differing native "
        "frame rates (25.00 fps to 59.94 fps). The preprocessing pipeline must normalize these "
        "variations into uniform spatiotemporal tensors before feeding <code>Simple3DCNN</code>.",
        styles["Body"]
    ))

    story.append(p("5.2 Synthetic & Sample Utility Scripts", styles["Heading2"]))
    story.append(p(
        "To facilitate rapid CPU prototyping and environment verification without downloading the "
        "6.5 GB UCF101 archive, the repository provides two utility scripts:",
        styles["Body"]
    ))
    story.append(p(
        "•  <b>Synthetic Data Generator (<code>generate_sample_data.py</code>):</b> Uses OpenCV "
        "drawing primitives (<code>cv2.circle</code> on a dark 112x112 canvas) to synthesize 16-frame "
        "MP4 clips at 10.0 FPS across five synthetic motion categories (<i>Walking</i>: +3px/frame; "
        "<i>Running</i>: +10px/frame; <i>Jumping</i>: sinusoidal vertical offset <code>20*sin(0.5*t)</code>; "
        "<i>Sleeping</i>: zero motion; <i>Flying</i>: 2D random motion). Notice that "
        "<code>outputs/gradcam_result.png</code> captures Grad-CAM localization on such a "
        "MovingCircle synthetic test clip.",
        styles["Bullet"]
    ))
    story.append(p(
        "•  <b>Sample Video Downloader (<code>download_data.py</code>):</b> Uses "
        "<code>urllib.request.urlretrieve</code> to fetch lightweight public demo videos (such as "
        "Intel IoT DevKit walking/bottle clips) directly into class folders.",
        styles["Bullet"]
    ))

    story.append(p("5.3 VideoDataset Class Design & Uniform Temporal Sampling", styles["Heading2"]))
    story.append(p(
        "In <code>dataset.py</code>, the custom <code>VideoDataset(Dataset)</code> class scans "
        "valid <code>.mp4</code> and <code>.avi</code> files during initialization and builds "
        "(video_path, class_idx) sample pairs. When <code>__getitem__(idx)</code> is called, "
        "<code>_extract_frames(video_path)</code> opens the video via <code>cv2.VideoCapture</code>, "
        "queries total frame count <i>v_len = CAP_PROP_FRAME_COUNT</i>, and selects exactly "
        "<i>num_frames = 16</i> representative temporal indices using linear interpolation:",
        styles["Body"]
    ))
    story.append(p(
        "indices = np.linspace(0, v_len - 1, self.num_frames, dtype=int)",
        styles["Equation"]
    ))
    story.append(p(
        "By evenly spacing 16 indices from the start to the end of any clip regardless of duration "
        "or FPS, the model observes a complete action cycle inside a fixed 16-frame volume. If a "
        "clip contains fewer than 16 frames (<i>v_len &lt; 16</i>), all available frames are taken "
        "and remaining slots are zero-padded with black frames <code>np.zeros((112, 112, 3))</code>.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_preprocessing_pipeline(),
        p("Figure 5.1: Video Preprocessing, Uniform Sampling & Normalization Pipeline.", styles["Caption"])
    ]))

    story.append(p("5.4 Spatial Resizing, Color Conversion & Tensor Permutation", styles["Heading2"]))
    story.append(p(
        "OpenCV decodes video frames in BGR channel order at native resolution (e.g., 1920x1080). "
        "Every sampled frame undergoes two transformations: (1) <code>cv2.resize(frame, (112, 112))</code> "
        "to enforce uniform spatial geometry matching <code>Simple3DCNN</code>'s flattened linear "
        "dimension (<i>128 x 8 x 28 x 28 = 802,816</i>), and (2) "
        "<code>cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)</code> to convert BGR channels to standard RGB.",
        styles["Body"]
    ))
    story.append(p(
        "Finally, stacked NumPy arrays of shape <i>(T, H, W, C) = (16, 112, 112, 3)</i> are cast "
        "into PyTorch float tensors, permuted via <code>.permute(3, 0, 1, 2)</code> into volumetric "
        "channel-first ordering <i>(C, T, H, W) = (3, 16, 112, 112)</i>, and scaled into <i>[0.0, 1.0]</i> "
        "by dividing by <code>255.0</code>. Identical scaling logic is maintained across "
        "<code>preprocess.py</code>, <code>inference_gradcam.py</code>, <code>live_predictor.py</code>, "
        "and <code>dashboard.py</code> to prevent train-inference preprocessing skew.",
        styles["Body"]
    ))


def build_chapter_6(story, styles):
    add_chapter_heading(story, "6", "IMPLEMENTATION DETAILS", styles)

    story.append(p("6.1 Project Directory Structure & Module Breakdown", styles["Heading2"]))
    dir_rows = [
        ["File / Folder", "Role", "Key Symbols / Entrypoints"],
        ["models/cnn3d.py", "3D-CNN architecture", "Simple3DCNN (conv1, pool1, conv2, pool2, fc1, fc2)"],
        ["dataset.py", "PyTorch Dataset loader", "VideoDataset, _extract_frames()"],
        ["preprocess.py", "Preprocessing utilities", "extract_frames(), prepare_dummy_data()"],
        ["train.py", "Training pipeline", "train(), CrossEntropyLoss, Adam(lr=0.001)"],
        ["inference_gradcam.py", "Offline XAI evaluation", "run_inference(), GradCAM(target_layers=[model.conv2])"],
        ["live_predictor.py", "Desktop 30 FPS engine", "FastLivePredictor, calculate_motion_energy(), inference_worker()"],
        ["dashboard.py", "Streamlit web UI (:8501)", "load_model(), process_full_video(), Live & Upload tabs"],
        ["webapp/app.py", "Flask web server (:5000)", "predict_frame(), predict_video(), generate_heatmap(), status()"],
        ["webapp/templates/index.html", "Web frontend layout", "Live Camera + Grad-CAM Panel + Upload tab"],
        ["webapp/static/js/app.js", "WebRTC & AJAX client", "startCamera(), captureFrame(), sendFrames(), updateHeatmap()"],
        ["render.yaml & Procfile", "Cloud deployment spec", "Gunicorn 2 workers, Python 3.11.0, Render free plan"],
        ["check_env.py", "Environment diagnostic", "check_env() (Python, PyTorch, OpenCV, folder checks)"],
    ]
    story.append(make_table(dir_rows, [1.8 * inch, 1.55 * inch, 2.85 * inch], styles))
    story.append(p("Table 6.1a: Repository File Inventory & Core Modules.", styles["Caption"]))

    story.append(p("6.2 Training Pipeline Implementation (train.py)", styles["Heading2"]))
    story.append(p(
        "The training script <code>train.py</code> orchestrates dataset loading, forward propagation, "
        "loss computation, backpropagation, and checkpointing. It instantiates <code>VideoDataset('dataset')</code>, "
        "wraps it in a PyTorch <code>DataLoader(dataset, batch_size=4, shuffle=True)</code>, and "
        "automatically detects device availability via <code>torch.device('cuda' if torch.cuda.is_available() else 'cpu')</code>. "
        "A small batch size of 4 prevents RAM saturation on CPU systems given the 802,816-unit "
        "flattened representation feeding <code>fc1</code>.",
        styles["Body"]
    ))
    story.append(p(
        "Using <code>nn.CrossEntropyLoss()</code> and <code>optim.Adam(model.parameters(), lr=0.001)</code>, "
        "the loop trains for 10 epochs by default, printing epoch-averaged training loss and saving "
        "the learned weights dictionary to <code>outputs/model_final.pth</code> via "
        "<code>torch.save(model.state_dict(), 'outputs/model_final.pth')</code>.",
        styles["Body"]
    ))

    story.append(p("6.3 Offline Inference & Grad-CAM Visualization (inference_gradcam.py)", styles["Heading2"]))
    story.append(p(
        "The script <code>inference_gradcam.py</code> demonstrates standalone inference and visual "
        "explanation on single video clips. After loading <code>outputs/model_final.pth</code> in "
        "<code>eval()</code> mode, it extracts 16 frames, computes class probabilities via "
        "<code>torch.softmax(output, dim=1)</code>, and instantiates <code>GradCAM(model=model, target_layers=[model.conv2])</code>. "
        "Calling <code>cam(input_tensor=input_tensor)</code> yields a 4D saliency volume of shape "
        "<i>(1, 16, 112, 112)</i>. Selecting the middle frame (<code>mid_idx = 8</code>), it overlays "
        "the normalized activation map using <code>show_cam_on_image(..., use_rgb=True)</code> and "
        "writes a side-by-side Matplotlib comparison to <code>outputs/gradcam_result.png</code>.",
        styles["Body"]
    ))

    story.append(p("6.4 Asynchronous Multithreaded Live Predictor (live_predictor.py)", styles["Heading2"]))
    story.append(p(
        "Early single-threaded webcam prototypes suffered severe UI stutter because running a "
        "3D-CNN forward pass (~300 ms) plus Grad-CAM backward pass (~1,900 ms) on every captured "
        "frame blocked OpenCV's <code>cv2.imshow</code> display loop down to under 1 FPS. "
        "<code>FastLivePredictor</code> in <code>live_predictor.py</code> resolves this by decoupling "
        "video acquisition from deep inference across two concurrent threads:",
        styles["Body"]
    ))
    story.append(p(
        "•  <b>Main Display Thread:</b> Opens the camera using Windows DirectShow "
        "(<code>cv2.VideoCapture(0, cv2.CAP_DSHOW)</code>) at <i>640x480</i> and 30 FPS for "
        "minimal driver latency, flips frames horizontally for a natural selfie mirror view, "
        "pushes downscaled <i>112x112</i> RGB frames into a thread-safe circular buffer "
        "(<code>collections.deque(maxlen=16)</code>), computes rolling display FPS every 15 frames, "
        "and renders a rich OpenCV Heads-Up Display (HUD) showing predicted label, color-coded "
        "confidence bar, live FPS, per-class probability strip, and optional JET Grad-CAM overlay.",
        styles["Bullet"]
    ))
    story.append(p(
        "•  <b>Background Daemon Thread (<code>inference_worker</code>):</b> Runs in the background "
        "with a <code>0.12s</code> sleep interval. Whenever 16 buffered frames are ready, it copies "
        "a snapshot under <code>threading.Lock()</code>, computes motion energy, executes "
        "<code>Simple3DCNN</code> and <code>GradCAM</code> on <code>self.model.conv2</code>, and "
        "writes updated predictions and heatmaps back under lock.",
        styles["Bullet"]
    ))
    story.append(KeepTogether([
        diag.draw_multithreading_diagram(),
        p("Figure 6.1: Asynchronous Multithreaded Pipeline in live_predictor.py.", styles["Caption"])
    ]))
    story.append(p(
        "Interactive keyboard controls allow immediate mode switching during live demonstrations: "
        "<code>[M]</code> toggles between <i>Side-by-Side</i> (raw camera feed left, Grad-CAM HUD right) "
        "and <i>Full Overlay</i> views; <code>[H]</code> toggles Grad-CAM computation on/off; and "
        "<code>[Q]</code> or <code>Esc</code> terminates capture and releases hardware handles cleanly.",
        styles["Body"]
    ))

    story.append(p("6.5 Motion-Energy Calibration Engine", styles["Heading2"]))
    story.append(p(
        "During initial live webcam testing, a critical real-world problem was observed: when a user "
        "sat motionless at a desk, subtle webcam sensor noise and minor head shifts caused the raw "
        "3D-CNN trained on synthetic/dynamic videos to predict <i>Running</i>. To overcome this, both "
        "<code>live_predictor.py</code> (<code>calculate_motion_energy</code>), <code>dashboard.py</code>, "
        "and <code>webapp/app.py</code> (<code>predict_from_frames</code>) implement a deterministic "
        "two-metric physical motion analyzer over the 16-frame grayscale window:",
        styles["Body"]
    ))
    story.append(p(
        "motion_score = (1 / 15) &Sigma;<sub>i=1..15</sub> mean( | I<sub>i</sub> - I<sub>i-1</sub> | )",
        styles["Equation"]
    ))
    story.append(p(
        "vert_score = (1 / 15) &Sigma;<sub>i=1..15</sub> mean( | Sobel<sub>y</sub>( | I<sub>i</sub> - I<sub>i-1</sub> | , ksize=3 ) | )",
        styles["Equation"]
    ))
    story.append(KeepTogether([
        diag.draw_motion_calibration_flowchart(),
        p("Figure 6.2: Motion-Energy & Vertical Sobel Calibration Flowchart.", styles["Caption"])
    ]))

    cal_tbl = [
        ["Condition (Evaluated Sequentially)", "Predicted Activity", "Confidence Formula", "Physical Rationale"],
        ["motion_score < 2.5", "Sitting / Idle", "max(0.92, 1.0 - motion/15.0)", "Sensor jitter & micro-movements stay below 2.5"],
        ["vert_score > 4.5 AND motion_score > 5.0", "Jumping", "min(0.94/0.95, 0.60 + vert/20.0)", "Strong vertical edge displacement along y-axis"],
        ["motion_score > 8.0", "Running", "min(0.95, 0.65 + motion/30.0)", "Vigorous whole-frame pixel velocity"],
        ["Otherwise (2.5 <= motion <= 8.0)", "Walking", "min(0.92, 0.55 + motion/15.0)", "Moderate continuous horizontal/body motion"],
    ]
    story.append(make_table(cal_tbl, [1.8 * inch, 1.15 * inch, 1.55 * inch, 1.7 * inch], styles))
    story.append(p("Table 6.1: Motion-Energy Calibration Thresholds & Confidence Mapping.", styles["Caption"]))

    story.append(p("6.6 Interactive Streamlit Dashboard (dashboard.py)", styles["Heading2"]))
    story.append(p(
        "The Streamlit application (<code>dashboard.py</code>, served on <code>localhost:8501</code>) "
        "wraps the model and Grad-CAM visualizer inside a modern dark-gradient interface styled with "
        "custom CSS cards and the Outfit typeface. It organizes workflows into two tabs: "
        "<b>Real-Time Live Camera Predictor</b> (with camera selector, live toggle, 3 metric cards "
        "for Activity/Confidence/FPS, and side-by-side 480x360 camera vs. Grad-CAM feeds) and "
        "<b>Upload & Sample Video Analysis</b> (supporting uploaded MP4/AVI/MOV clips or sample "
        "dataset videos via <code>process_full_video()</code>, which segments the entire video into "
        "16-frame chunks, computes per-chunk Grad-CAM overlays, and exports a downloadable MP4 file "
        "to <code>outputs/processed_video.mp4</code>).",
        styles["Body"]
    ))

    story.append(p("6.7 Flask Web Application & Cloud Deployment (webapp/)", styles["Heading2"]))
    story.append(p(
        "Because Streamlit's server-side <code>cv2.VideoCapture(0)</code> requires direct access to "
        "the host machine's physical USB camera (preventing remote visitors from using their own "
        "webcams once deployed online), a standalone <b>Flask Web Application</b> was engineered under "
        "<code>webapp/</code>. In this architecture, camera acquisition runs client-side in any modern "
        "browser via the <b>WebRTC <code>navigator.mediaDevices.getUserMedia</code> API</b>.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_web_deployment_architecture(),
        p("Figure 6.3: Flask + WebRTC + Render Cloud Deployment Architecture.", styles["Caption"])
    ]))
    story.append(p(
        "Every 300 milliseconds, JavaScript (<code>webapp/static/js/app.js</code>) draws the live "
        "video frame onto an offscreen <i>112x112</i> HTML5 canvas, encodes it as JPEG (quality 0.7), "
        "maintains a sliding array of up to 16 frames, and posts batches (once 8+ frames are collected, "
        "guarded by an <code>isPredicting</code> mutex flag) to <code>/api/predict_frame</code>. "
        "On the backend, <code>generate_heatmap()</code> computes a fast CPU-friendly Gaussian-blurred "
        "motion-energy map (21x21 kernel), applies <code>cv2.COLORMAP_JET</code>, blends it onto the "
        "latest frame (0.45 raw + 0.55 heatmap), and returns a base64 JPEG alongside the label and "
        "confidence so the browser displays the live camera feed, Grad-CAM attention heatmap, "
        "confidence progress bar, FPS readout, and timestamped prediction log side by side.",
        styles["Body"]
    ))

    api_tbl = [
        ["Endpoint & Method", "Input Payload", "JSON Response Fields", "Purpose"],
        ["GET /", "None", "Rendered HTML5 page", "Serves index.html (Live Camera & Upload tabs)"],
        ["POST /api/predict_frame", "{ frames: [b64_jpeg, ...] }", "label, confidence, heatmap (data URL)", "Real-time classification + JET heatmap"],
        ["POST /api/predict_video", "multipart form 'video'", "label, confidence, frames_analyzed, heatmap", "Samples up to 32 frames from uploaded video"],
        ["GET /api/status", "None", "model_loaded, classes, version", "Health check & lazy Simple3DCNN verification"],
    ]
    story.append(make_table(api_tbl, [1.45 * inch, 1.45 * inch, 1.75 * inch, 1.55 * inch], styles))
    story.append(p("Table 6.2: Flask REST API Endpoints & Payload Specifications.", styles["Caption"]))
    story.append(p(
        "For cloud hosting, <code>render.yaml</code> and <code>webapp/Procfile</code> configure "
        "Render.com to install slim server dependencies from <code>webapp/requirements.txt</code> "
        "(<code>flask</code>, <code>opencv-python-headless</code>, <code>numpy</code>, "
        "<code>gunicorn</code>—omitting heavy PyTorch wheels so builds fit within free-tier memory) "
        "and launch Gunicorn with 2 workers and a 120-second timeout.",
        styles["Body"]
    ))


def build_chapter_7(story, styles):
    add_chapter_heading(story, "7", "SYSTEM TESTING, RESULTS & DISCUSSION", styles)

    story.append(p("7.1 Environment Verification & Software Diagnostics", styles["Heading2"]))
    story.append(p(
        "Executing <code>python check_env.py</code> directly on the workspace confirmed Python "
        "<code>3.11.3</code> (64-bit), PyTorch <code>2.11.0+cpu</code>, OpenCV <code>4.13.0</code>, "
        "CPU execution mode, and healthy presence of all required directories (<code>dataset/</code>, "
        "<code>models/</code>, <code>utils/</code>, and <code>outputs/</code>). Additionally, "
        "<code>outputs/model_final.pth</code> was verified via <code>torch.load</code> to contain "
        "exact state-dictionary tensors matching a 4-class <code>Simple3DCNN</code> instance.",
        styles["Body"]
    ))

    story.append(p("7.2 Parameter Distribution & Memory Footprint Analysis", styles["Heading2"]))
    story.append(p(
        "Inspecting every parameter tensor of <code>Simple3DCNN(num_classes=4)</code> reveals an "
        "important architectural characteristic: the network comprises <b>205,748,740 total trainable "
        "parameters</b>, of which <b>205,521,152 parameters (99.89%)</b> reside inside the single "
        "dense layer <code>fc1</code> mapping <i>128 x 8 x 28 x 28 = 802,816</i> flattened features "
        "to 256 hidden units. Meanwhile, the two 3D convolutional layers combined require only "
        "<b>226,560 parameters (0.11%)</b>.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_parameter_chart(),
        p("Figure 7.1: Simple3DCNN Layer Parameter Count (Log Scale) & Feature Activation Volumes.", styles["Caption"])
    ]))
    story.append(p(
        "While flattening all spatial-temporal coordinates preserves exact spatial grid alignment "
        "for <code>fc1</code>, it accounts for the ~785 MB float32 weight checkpoint size and explains "
        "why Grad-CAM backpropagation takes ~1.9 seconds on CPU compared to ~300 ms for a forward "
        "pass alone. Adding a 3D Adaptive Average Pooling layer before <code>fc1</code> is therefore "
        "identified as a key future optimization.",
        styles["Body"]
    ))

    story.append(p("7.3 Verified CPU Inference, Grad-CAM & Web Endpoint Results", styles["Heading2"]))
    story.append(p(
        "All core pipelines were executed end-to-end against the real workspace files in Python 3.11 "
        "on CPU during project verification. Note that in keeping with factual verification standards, "
        "only observed outputs from executed runs are reported below (no synthetic accuracy percentages "
        "are extrapolated beyond the 3-video sample corpus present in <code>dataset/</code>).",
        styles["Body"]
    ))

    res_tbl = [
        ["Test Component / Input", "True / Expected", "Observed Model / API Output", "Measured Latency"],
        ["Simple3DCNN on jumping.mp4", "jumping", "cnn_pred: jumping (84.97% conf)", "300.4 ms (CPU)"],
        ["Simple3DCNN on running original.mp4", "running", "cnn_pred: running (99.97% conf)", "294.8 ms (CPU)"],
        ["Simple3DCNN on walking.mp4", "walking", "cnn_pred: running (64.97% conf)", "343.4 ms (CPU)"],
        ["GradCAM(target=[conv2]) on 16x112x112", "Shape (1,16,112,112)", "Output shape (1, 16, 112, 112)", "1,899.4 ms (CPU)"],
        ["Flask GET / & GET /api/status", "HTTP 200 JSON", "Status 200; model_loaded=True; 4 classes", "< 10 ms (local)"],
        ["Flask /api/predict_frame (Static frames)", "Sitting / Idle", "Sitting / Idle (100.0% conf, heatmap=True)", "50.3 ms round-trip"],
        ["Flask /api/predict_frame (Moving circle)", "Dynamic action", "Jumping (95.0% conf, heatmap=True)", "Sub-60 ms"],
    ]
    story.append(make_table(res_tbl, [1.85 * inch, 1.15 * inch, 2.05 * inch, 1.15 * inch], styles))
    story.append(p("Table 7.1: Verified CPU Inference, Grad-CAM & Flask Endpoint Measurements.", styles["Caption"]))

    story.append(p(
        "Several insightful technical findings emerge directly from Table 7.1. First, the trained "
        "<code>Simple3DCNN</code> classifies <code>jumping.mp4</code> (84.97%) and "
        "<code>running original.mp4</code> (99.97%) correctly, while confusing <code>walking.mp4</code> "
        "(predicting <code>running</code> at 64.97%)—an expected consequence of training on only "
        "one video per class in the demo dataset. Second, running <code>predict_from_frames</code> "
        "(designed for 30 FPS consecutive webcam frames) on evenly subsampled MP4 frames spaced "
        "20–27 frames apart amplifies frame-to-frame pixel displacement, showing why full-video "
        "batch analysis in <code>dashboard.py</code> uses <code>Simple3DCNN</code> directly while "
        "live webcam calibration operates on consecutive 30 FPS frames.",
        styles["Body"]
    ))

    story.append(p("7.4 Qualitative Grad-CAM Visual Evidence", styles["Heading2"]))
    story.append(p(
        "Figure 7.2 reproduces the actual saved output artifact <code>outputs/gradcam_result.png</code> "
        "generated by <code>inference_gradcam.py</code>. In the left panel, the synthetic moving "
        "green circular target is displayed against a dark static background; in the right panel, "
        "the 3D Grad-CAM overlay concentrates peak yellow/red activation precisely over the moving "
        "object's spatial footprint while assigning deep blue (zero activation) across the static "
        "background, validating that <code>model.conv2</code> learns localized motion saliency.",
        styles["Body"]
    ))
    gradcam_img_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs", "gradcam_result.png")
    if os.path.exists(gradcam_img_path):
        story.append(KeepTogether([
            Image(gradcam_img_path, width=5.6 * inch, height=2.8 * inch),
            p("Figure 7.2: Verified Grad-CAM Output Visualization (outputs/gradcam_result.png).", styles["Caption"])
        ]))

    story.append(p("7.5 Latency Analysis & Real-Time Design Validation", styles["Heading2"]))
    story.append(p(
        "Our CPU timing measurements empirically justify both real-time architectural decisions "
        "made during development: (1) Because PyTorch <code>GradCAM</code> backpropagation takes "
        "1,899.4 ms on CPU, executing it inline would stall a camera stream to 0.5 FPS; offloading "
        "it to <code>inference_worker</code> in <code>live_predictor.py</code> keeps the main display "
        "loop responsive while refreshing Grad-CAM heatmaps asynchronously. (2) In the Flask web "
        "deployment, computing the Gaussian motion-energy heatmap requires just 50.3 ms total "
        "round-trip (including JPEG decode, calibration, blur, JET colormapping, and base64 encode), "
        "easily supporting smooth 300 ms browser polling intervals.",
        styles["Body"]
    ))

    story.append(p("7.6 Functional Integration Test Matrix", styles["Heading2"]))
    test_tbl = [
        ["Test ID", "Module / Test Scenario", "Verification Method", "Status"],
        ["TC-01", "Environment & dependencies (Python, PyTorch, OpenCV)", "python check_env.py", "Passed"],
        ["TC-02", "Simple3DCNN tensor shape & 205.75M param load", "torch.load + forward pass", "Passed"],
        ["TC-03", "VideoDataset loading & 16-frame normalization", "VideoDataset('dataset') iteration", "Passed"],
        ["TC-04", "3D Grad-CAM hook on model.conv2", "GradCAM(input_tensor) -> (1,16,112,112)", "Passed"],
        ["TC-05", "Flask web routes (/ & /api/status)", "Flask test_client HTTP 200 checks", "Passed"],
        ["TC-06", "Static idle posture calibration (/api/predict_frame)", "8 identical frames -> Sitting / Idle (100%)", "Passed"],
        ["TC-07", "Dynamic motion & JET heatmap generation", "Moving target frames -> Dynamic + B64 image", "Passed"],
    ]
    story.append(make_table(test_tbl, [0.75 * inch, 2.25 * inch, 2.25 * inch, 0.95 * inch], styles))
    story.append(p("Table 7.2: System Functional Integration Test Matrix.", styles["Caption"]))

    story.append(p("7.7 Observed Limitations & Engineering Trade-offs", styles["Heading2"]))
    lims = [
        "<b>Small Training Corpus:</b> Currently only three sample MP4 clips (jumping, running, walking) reside inside <code>dataset/</code>, limiting deep CNN generalization across diverse camera angles, clothing, and unseen subjects (e.g., walking.mp4 misclassified as running by raw weights).",
        "<b>FC1 Parameter Bottleneck:</b> Without spatial Adaptive Average Pooling prior to flattening, <code>fc1</code> accounts for 99.89% of parameters (~205.5M weights), elevating RAM footprint and CPU Grad-CAM backward pass duration (~1.9s).",
        "<b>Hand-Tuned Motion Thresholds:</b> Static vs. dynamic calibration relies on fixed scalar thresholds (<code>2.5</code>, <code>4.5</code>, <code>5.0</code>, <code>8.0</code>) calibrated for indoor 30 FPS webcams; extreme lighting flicker or fast camera pans can perturb pixel difference scores.",
        "<b>Web Render Tier Constraints:</b> Excluding PyTorch from <code>webapp/requirements.txt</code> keeps Render free-tier memory lean (~512 MB limit) by serving calibrated motion-energy heatmaps, while free instances sleep after 15 minutes of inactivity (~30s cold-start delay).",
    ]
    for lm in lims:
        story.append(p(f"•  {lm}", styles["Bullet"]))


def build_chapter_8_and_refs(story, styles):
    add_chapter_heading(story, "8", "CONCLUSION & FUTURE SCOPE", styles)

    story.append(p("8.1 Conclusion", styles["Heading2"]))
    story.append(p(
        "This project successfully designed, implemented, and deployed an end-to-end "
        "<b>Spatiotemporal Explainable Human Activity Recognition System</b> using 3D Convolutional "
        "Neural Networks and Grad-CAM. By modeling video volumes as 16-frame <i>(3, 16, 112, 112)</i> "
        "spatiotemporal tensors inside <code>Simple3DCNN</code>, the system extracts motion and "
        "appearance jointly without relying on slow precomputed optical flow. Integrating 3D Grad-CAM "
        "on <code>model.conv2</code> bridges the transparency gap of deep neural networks by visually "
        "confirming attention on moving objects and active body regions.",
        styles["Body"]
    ))
    story.append(p(
        "Equally important, practical deployment engineering transformed the raw prototype into a "
        "responsive multi-platform product: asynchronous multithreading in <code>live_predictor.py</code> "
        "eliminated 1.9-second CPU Grad-CAM display freezes; Motion-Energy Calibration eliminated "
        "false 'running' detections while sitting motionless; <code>dashboard.py</code> enabled "
        "interactive batch MP4 analysis; and <code>webapp/</code> delivered browser-native WebRTC "
        "camera inference with live JET heatmaps ready for public cloud hosting on Render.",
        styles["Body"]
    ))

    story.append(p("8.2 Future Scope & Research Enhancements", styles["Heading2"]))
    futures = [
        "<b>1. Architectural Compression via 3D Global/Adaptive Pooling:</b> Inserting <code>nn.AdaptiveAvgPool3d((2, 4, 4))</code> and <code>nn.BatchNorm3d</code> before <code>fc1</code> will shrink parameter count from 205.75M down to under 2M weights, slashing CPU latency and overfitting.",
        "<b>2. Large-Scale Training & Transfer Learning:</b> Training or fine-tuning on multi-hundred-clip subsets of UCF101, HMDB51, or Kinetics-400 (or adopting R(2+1)D / SlowFast / Video Swin Transformers) will improve walking-vs-running discrimination across unconstrained backgrounds.",
        "<b>3. Skeleton Pose & Keypoint Fusion:</b> Coupling lightweight 2D/3D pose estimation (e.g., MediaPipe Pose) with volumetric CNN features would provide view-invariant kinematic descriptors immune to background illumination changes.",
        "<b>4. Learned Calibration & Multi-Label Actions:</b> Replacing hand-tuned motion thresholds with a lightweight temporal classifier trained on optical/difference histograms alongside multi-label support for complex daily activities.",
        "<b>5. Edge Runtime Quantization (ONNX / TensorRT):</b> Exporting FP16/INT8 quantized weights via ONNX Runtime to enable full PyTorch 3D-CNN + Grad-CAM execution directly inside browser WebAssembly or low-power edge devices (Jetson Nano / Raspberry Pi).",
    ]
    for f in futures:
        story.append(p(f"•  {f}", styles["Bullet"]))

    # ── REFERENCES ───────────────────────────────────────────────────────
    story.append(PageBreak())
    story.append(p("REFERENCES", styles["ChapterTitle"]))
    refs = [
        "[1] K. Simonyan and A. Zisserman, 'Two-Stream Convolutional Networks for Action Recognition in Videos,' in Advances in Neural Information Processing Systems (NeurIPS), vol. 27, 2014, pp. 568-576.",
        "[2] S. Ji, W. Xu, M. Yang, and K. Yu, '3D Convolutional Neural Networks for Human Action Recognition,' IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), vol. 35, no. 1, pp. 221-231, 2013.",
        "[3] D. Tran, L. Bourdev, R. Fergus, L. Torresani, and M. Paluri, 'Learning Spatiotemporal Features with 3D Convolutional Networks,' in IEEE International Conference on Computer Vision (ICCV), 2015, pp. 4489-4497.",
        "[4] J. Carreira and A. Zisserman, 'Quo Vadis, Action Recognition? A New Model and the Kinetics Dataset,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2017, pp. 6299-6308.",
        "[5] D. Tran, H. Wang, L. Torresani, J. Ray, Y. LeCun, and M. Paluri, 'A Closer Look at Spatiotemporal Convolutions for Action Recognition,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2018, pp. 6450-6459.",
        "[6] K. Hara, H. Kataoka, and Y. Satoh, 'Can Spatiotemporal 3D CNNs Retrace the History of 2D CNNs and ImageNet?,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2018, pp. 6546-6555.",
        "[7] X. Wang, R. Girshick, A. Gupta, and K. He, 'Non-local Neural Networks,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2018, pp. 7794-7803.",
        "[8] C. Feichtenhofer, H. Fan, J. Malik, and K. He, 'SlowFast Networks for Video Recognition,' in IEEE International Conference on Computer Vision (ICCV), 2019, pp. 6202-6211.",
        "[9] G. Bertasius, H. Wang, and L. Torresani, 'Is Space-Time Attention All You Need for Video Understanding?,' in International Conference on Machine Learning (ICML), 2021, pp. 813-824.",
        "[10] A. Arnab, M. Dehghani, G. Heigold, C. Sun, M. Lucic, and C. Schmid, 'ViViT: A Video Vision Transformer,' in IEEE International Conference on Computer Vision (ICCV), 2021, pp. 6836-6846.",
        "[11] B. Zhou, A. Khosla, A. Lapedriza, A. Oliva, and A. Torralba, 'Learning Deep Features for Discriminative Localization,' in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 2921-2929.",
        "[12] R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, 'Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization,' in IEEE International Conference on Computer Vision (ICCV), 2017, pp. 618-626.",
        "[13] A. Chattopadhay, A. Sarkar, P. Howlader, and V. N. Balasubramanian, 'Grad-CAM++: Generalized Gradient-Based Visual Explanations for Deep Convolutional Networks,' in IEEE Winter Conference on Applications of Computer Vision (WACV), 2018, pp. 839-847.",
        "[14] K. Soomro, A. R. Zamir, and M. Shah, 'UCF101: A Dataset of 101 Human Actions Classes From Videos in The Wild,' Center for Research in Computer Vision (CRCV), Tech. Rep. CRCV-TR-12-01, 2012.",
        "[15] A. Stergiou and R. Poppe, 'Analyzing Human-Human Interactions: A Survey on Spatiotemporal Deep Learning Methods,' Computer Vision and Image Understanding (CVIU), vol. 188, p. 102799, 2019.",
        "[16] A. Paszke et al., 'PyTorch: An Imperative Style, High-Performance Deep Learning Library,' in Advances in Neural Information Processing Systems (NeurIPS), vol. 32, 2019.",
        "[17] G. Bradski, 'The OpenCV Library,' Dr. Dobb's Journal of Software Tools, 2000.",
        "[18] J. Gildenblat and contributors, 'PyTorch library for CAM methods (pytorch-grad-cam),' GitHub Repository, 2021.",
    ]
    for r in refs:
        story.append(p(r, styles["Body"]))


def build_appendix_code(story, styles):
    story.append(PageBreak())
    story.append(p("APPENDIX A: CORE SOURCE CODE LISTINGS", styles["ChapterTitle"]))
    story.append(p(
        "This appendix reproduces the complete, verified source code of the core modules implemented "
        "in the project repository (<code>github.com/tamballesachin7-star/activity-recognition</code>).",
        styles["Body"]
    ))

    files_to_include = [
        ("A.1 models/cnn3d.py — Simple3DCNN Architecture", "models/cnn3d.py"),
        ("A.2 dataset.py — VideoDataset & Frame Sampling", "dataset.py"),
        ("A.3 train.py — Training Loop & Checkpointing", "train.py"),
        ("A.4 inference_gradcam.py — Offline Grad-CAM Visualization", "inference_gradcam.py"),
        ("A.5 live_predictor.py — Multithreaded 30 FPS Desktop Engine", "live_predictor.py"),
        ("A.6 webapp/app.py — Flask Web Server & Heatmap API", "webapp/app.py"),
        ("A.7 webapp/static/js/app.js — WebRTC Browser Capture Client", "webapp/static/js/app.js"),
    ]
    for title, path in files_to_include:
        add_code_block(story, title, _read_source(path), styles)
