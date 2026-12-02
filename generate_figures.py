"""
Generate accurate diagrams, flowcharts, and charts for the Detailed Project Report.
All layer shapes, parameters, and thresholds reflect the actual codebase.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), 'paper_figures')
os.makedirs(OUT_DIR, exist_ok=True)

NAVY    = '#0f172a'
BLUE    = '#2563eb'
LBLUE   = '#dbeafe'
SKY     = '#e0f2fe'
GREEN   = '#16a34a'
LGREEN  = '#dcfce7'
AMBER   = '#d97706'
LAMBER  = '#fef3c7'
RED     = '#dc2626'
LRED    = '#fee2e2'
PURPLE  = '#7c3aed'
LPURPLE = '#ede9fe'
GRAY    = '#475569'
LGRAY   = '#f1f5f9'
WHITE   = '#ffffff'


def box(ax, x, y, w, h, text, fc=LBLUE, ec=BLUE, fs=8, fw='bold', tc=NAVY):
    rect = FancyBboxPatch((x - w/2, y - h/2), w, h,
                          boxstyle="round,pad=0.06", fc=fc, ec=ec, lw=1.4)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=fs,
            fontweight=fw, color=tc, fontfamily='sans-serif')


def arrow(ax, x1, y1, x2, y2, color=GRAY, style='->'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=1.4))


def fig1_system_architecture():
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.0)
    ax.axis('off')
    ax.set_title('System Architecture: Spatiotemporal HAR with 3D-CNN & Grad-CAM',
                 fontsize=10.5, fontweight='bold', pad=10, color=NAVY)

    # Layer 1: Input & Client Interfaces
    r1 = FancyBboxPatch((0.2, 3.3), 2.7, 2.3, boxstyle="round,pad=0.08",
                        fc='#eff6ff', ec=BLUE, lw=1.6, linestyle='--')
    ax.add_patch(r1)
    ax.text(1.55, 5.4, 'Input & User Interfaces', fontsize=8, fontweight='bold', color=BLUE, ha='center')
    box(ax, 1.55, 4.85, 2.2, 0.55, 'Native Desktop Predictor\n(live_predictor.py, OpenCV)', fs=7, fc=LBLUE)
    box(ax, 1.55, 4.15, 2.2, 0.55, 'Streamlit Dashboard\n(dashboard.py, :8501)', fs=7, fc=LBLUE)
    box(ax, 1.55, 3.55, 2.2, 0.45, 'Flask + WebRTC UI\n(webapp/index.html, :5000)', fs=7, fc=SKY)

    # Layer 2: Processing & Inference Server
    r2 = FancyBboxPatch((3.6, 3.3), 3.2, 2.3, boxstyle="round,pad=0.08",
                        fc=LGREEN, ec=GREEN, lw=1.6, linestyle='--')
    ax.add_patch(r2)
    ax.text(5.2, 5.4, 'Processing & Inference Tier', fontsize=8, fontweight='bold', color=GREEN, ha='center')
    box(ax, 5.2, 4.85, 2.6, 0.55, '16-Frame Buffer & Sampler\n(112x112 RGB, [0,1] Norm)', fs=7, fc='#bbf7d0', ec=GREEN)
    box(ax, 5.2, 4.15, 2.6, 0.55, 'Motion-Energy Analyzer\n(Frame Diff + Vertical Sobel)', fs=7, fc='#bbf7d0', ec=GREEN)
    box(ax, 5.2, 3.55, 2.6, 0.45, 'Flask REST API / Threading\n(/api/predict_frame, _video)', fs=7, fc=LGRAY, ec=GRAY)

    # Layer 3: Deep Learning & XAI Core
    r3 = FancyBboxPatch((7.5, 3.3), 2.8, 2.3, boxstyle="round,pad=0.08",
                        fc=LPURPLE, ec=PURPLE, lw=1.6, linestyle='--')
    ax.add_patch(r3)
    ax.text(8.9, 5.4, 'Deep Learning & XAI Core', fontsize=8, fontweight='bold', color=PURPLE, ha='center')
    box(ax, 8.9, 4.85, 2.3, 0.55, 'Simple3DCNN Model\n(Conv3D + MaxPool3D + FC)', fs=7, fc='#ddd6fe', ec=PURPLE)
    box(ax, 8.9, 4.15, 2.3, 0.55, '3D Grad-CAM Engine\n(Target: model.conv2)', fs=7, fc='#ddd6fe', ec=PURPLE)
    box(ax, 8.9, 3.55, 2.3, 0.45, 'Saved Weights\n(outputs/model_final.pth)', fs=7, fc=LAMBER, ec=AMBER)

    arrow(ax, 2.95, 4.5, 3.55, 4.5)
    arrow(ax, 6.85, 4.5, 7.45, 4.5)

    # Bottom: End-to-end Pipeline Summary
    box(ax, 1.55, 1.8, 2.3, 0.8, 'Video Stream / MP4\n(Webcam 30 FPS / Dataset)', fs=7.5, fc=LAMBER, ec=AMBER)
    box(ax, 5.2, 1.8, 2.6, 0.8, 'Tensor [B, 3, 16, 112, 112]\n+ Motion Descriptors', fs=7.5, fc=LAMBER, ec=AMBER)
    box(ax, 8.9, 1.8, 2.3, 0.8, 'Predicted Action + Conf.\n+ JET Attention Heatmap', fs=7.5, fc=LRED, ec=RED)

    arrow(ax, 2.75, 1.8, 3.85, 1.8)
    arrow(ax, 6.55, 1.8, 7.7, 1.8)
    arrow(ax, 1.55, 2.25, 1.55, 3.25)
    arrow(ax, 5.2, 2.25, 5.2, 3.25)
    arrow(ax, 8.9, 2.25, 8.9, 3.25)

    ax.text(5.25, 0.7, 'Four Target Classes: Sitting / Idle  |  Walking  |  Running  |  Jumping',
            ha='center', va='center', fontsize=8.5, fontweight='bold', color=NAVY,
            bbox=dict(boxstyle='round,pad=0.35', fc=LGRAY, ec=GRAY))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig1_architecture.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig2_cnn_architecture():
    """Matches exact Simple3DCNN in models/cnn3d.py"""
    fig, ax = plt.subplots(figsize=(10.5, 3.5))
    ax.set_xlim(0, 11.2)
    ax.set_ylim(0, 3.6)
    ax.axis('off')
    ax.set_title('Simple3DCNN Architecture (models/cnn3d.py) — Exact Layer & Tensor Flow',
                 fontsize=10.5, fontweight='bold', pad=10, color=NAVY)

    layers = [
        ('Input Clip\n(B, 3, 16,\n112, 112)',       0.95, LAMBER, AMBER),
        ('Conv3d (conv1)\n3 -> 64, k=3x3x3\npad=1 + ReLU', 2.45, LBLUE, BLUE),
        ('MaxPool3d\n(pool1)\nk=(1,2,2), s=(1,2,2)', 3.95, SKY, BLUE),
        ('Conv3d (conv2)\n64 -> 128, k=3x3x3\npad=1 + ReLU', 5.55, LBLUE, BLUE),
        ('MaxPool3d\n(pool2)\nk=(2,2,2), s=(2,2,2)', 7.05, SKY, BLUE),
        ('Flatten\n128x8x28x28\n= 802,816',         8.45, LGRAY, GRAY),
        ('Linear (fc1)\n802,816 -> 256\n+ ReLU',    9.75, LPURPLE, PURPLE),
        ('Linear (fc2)\n256 -> C\nLogits',          10.8, LRED, RED),
    ]

    for (text, x, fc, ec) in layers:
        box(ax, x, 1.9, 1.15, 0.95, text, fc=fc, ec=ec, fs=6.2, fw='bold')

    xs = [l[1] for l in layers]
    for i in range(len(xs) - 1):
        arrow(ax, xs[i] + 0.60, 1.9, xs[i+1] - 0.60, 1.9, color=GRAY)

    ax.annotate('Grad-CAM Target Layer\n(model.conv2)', xy=(5.55, 1.38), xytext=(5.55, 0.45),
                fontsize=7.2, ha='center', color=RED, fontweight='bold',
                arrowprops=dict(arrowstyle='->', color=RED, lw=1.6))

    shapes = [
        (0.95, '(B, 3, 16, 112, 112)'),
        (2.45, '(B, 64, 16, 112, 112)'),
        (3.95, '(B, 64, 16, 56, 56)'),
        (5.55, '(B, 128, 16, 56, 56)'),
        (7.05, '(B, 128, 8, 28, 28)'),
        (8.45, '(B, 802816)'),
        (9.75, '(B, 256)'),
        (10.8, '(B, 4)'),
    ]
    for x, s in shapes:
        ax.text(x, 2.75, s, ha='center', va='center', fontsize=5.6,
                color=NAVY, fontfamily='monospace', fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig2_cnn_arch.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig3_gradcam_pipeline():
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 4.6)
    ax.axis('off')
    ax.set_title('3D Grad-CAM Explainability Pipeline Flowchart',
                 fontsize=10.5, fontweight='bold', pad=10, color=NAVY)

    steps = [
        (1.3, 3.6, 'Input Video Volume\n(1, 3, 16, 112, 112)', LAMBER, AMBER),
        (1.3, 2.5, 'Forward Pass\nSimple3DCNN', LBLUE, BLUE),
        (1.3, 1.4, 'Target Logit Score\ny^c (Predicted Class)', LGREEN, GREEN),
        (4.3, 3.6, 'Activation Maps A^k\nconv2: (128, 16, 56, 56)', LPURPLE, PURPLE),
        (4.3, 2.5, 'Backward Gradients\nd(y^c) / d(A^k)', LPURPLE, PURPLE),
        (4.3, 1.4, 'Importance Weights\nalpha_k^c = GAP(grads)', LPURPLE, PURPLE),
        (7.3, 3.6, 'Weighted Combination\nReLU( sum_k alpha_k^c * A^k )', LRED, RED),
        (7.3, 2.5, 'Spatial Upsampling\nResize to (W, H) & Clip', LRED, RED),
        (7.3, 1.4, 'COLORMAP_JET\n+ Alpha Blend (0.55)', LRED, RED),
        (9.4, 2.5, 'Explainable\nHeatmap\nOverlay', LGREEN, GREEN),
    ]

    for (x, y, text, fc, ec) in steps:
        w = 1.25 if x > 9 else 2.05
        box(ax, x, y, w, 0.65, text, fc=fc, ec=ec, fs=6.5)

    arrow(ax, 1.3, 3.25, 1.3, 2.85)
    arrow(ax, 1.3, 2.15, 1.3, 1.75)
    arrow(ax, 2.35, 3.6, 3.25, 3.6)
    arrow(ax, 2.35, 1.4, 3.25, 2.5)
    arrow(ax, 4.3, 3.25, 4.3, 2.85)
    arrow(ax, 4.3, 2.15, 4.3, 1.75)
    arrow(ax, 5.35, 1.4, 6.25, 3.6)
    arrow(ax, 5.35, 3.6, 6.25, 3.6)
    arrow(ax, 7.3, 3.25, 7.3, 2.85)
    arrow(ax, 7.3, 2.15, 7.3, 1.75)
    arrow(ax, 8.35, 1.4, 8.75, 2.2)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig3_gradcam.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig4_preprocessing():
    fig, ax = plt.subplots(figsize=(10.2, 2.6))
    ax.set_xlim(0, 11.2)
    ax.set_ylim(0, 2.6)
    ax.axis('off')
    ax.set_title('Video Preprocessing & Tensor Formatting Pipeline (dataset.py / preprocess.py)',
                 fontsize=10.5, fontweight='bold', pad=8, color=NAVY)

    steps = [
        (0.95, 'Raw Video\n(.mp4 / .avi)', LAMBER, AMBER),
        (2.55, 'OpenCV\nVideoCapture', LBLUE, BLUE),
        (4.15, 'Even Sampling\nnp.linspace(0, N-1, 16)', LBLUE, BLUE),
        (5.75, 'Resize & RGB\n(112, 112), BGR->RGB', LBLUE, BLUE),
        (7.35, 'Zero Padding\nif len < 16 frames', LGREEN, GREEN),
        (8.95, 'Permute & Scale\n(C,T,H,W) / 255.0', LGREEN, GREEN),
        (10.4, 'Input Tensor\n(3, 16, 112, 112)', LPURPLE, PURPLE),
    ]

    for (x, text, fc, ec) in steps:
        box(ax, x, 1.3, 1.3, 0.85, text, fc=fc, ec=ec, fs=6.3)

    xs = [s[0] for s in steps]
    for i in range(len(xs) - 1):
        arrow(ax, xs[i] + 0.68, 1.3, xs[i+1] - 0.68, 1.3)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig4_preprocess.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig5_motion_calibration():
    fig, ax = plt.subplots(figsize=(8.2, 5.6))
    ax.set_xlim(0, 8.2)
    ax.set_ylim(-0.4, 6.0)
    ax.axis('off')
    ax.set_title('Motion-Energy Calibration Decision Flowchart (live_predictor.py & webapp)',
                 fontsize=10.5, fontweight='bold', pad=10, color=NAVY)

    box(ax, 4.0, 5.55, 2.6, 0.45, '16-Frame RGB Sliding Buffer', fc=LAMBER, ec=AMBER, fs=8)
    arrow(ax, 4.0, 5.30, 4.0, 4.98)

    box(ax, 4.0, 4.72, 3.0, 0.48, 'Compute motion_score\nMean |I_t - I_(t-1)| across 15 pairs', fc=LBLUE, ec=BLUE, fs=7)
    arrow(ax, 4.0, 4.46, 4.0, 4.15)

    box(ax, 4.0, 3.90, 3.0, 0.48, 'Compute vert_score\nMean |Sobel_y(I_t - I_(t-1))|', fc=LBLUE, ec=BLUE, fs=7)
    arrow(ax, 4.0, 3.64, 4.0, 3.35)

    d1 = plt.Polygon([[4.0, 3.32], [5.6, 2.85], [4.0, 2.38], [2.4, 2.85]], fc=LAMBER, ec=AMBER, lw=1.5)
    ax.add_patch(d1)
    ax.text(4.0, 2.85, 'motion_score\n< 2.5 ?', ha='center', va='center', fontsize=7, fontweight='bold', color=NAVY)
    ax.text(5.8, 2.97, 'Yes', fontsize=7.5, color=GREEN, fontweight='bold')
    arrow(ax, 5.6, 2.85, 6.55, 2.85)
    box(ax, 7.2, 2.85, 1.25, 0.48, 'Sitting / Idle\n(conf >= 92%)', fc=LGREEN, ec=GREEN, fs=7)

    ax.text(3.65, 2.22, 'No', fontsize=7.5, color=RED, fontweight='bold')
    arrow(ax, 4.0, 2.38, 4.0, 2.04)

    d2 = plt.Polygon([[4.0, 2.02], [5.85, 1.55], [4.0, 1.08], [2.15, 1.55]], fc=LPURPLE, ec=PURPLE, lw=1.5)
    ax.add_patch(d2)
    ax.text(4.0, 1.55, 'vert_score > 4.5\nAND motion > 5.0?', ha='center', va='center', fontsize=6.2, fontweight='bold', color=NAVY)
    ax.text(6.0, 1.67, 'Yes', fontsize=7.5, color=GREEN, fontweight='bold')
    arrow(ax, 5.85, 1.55, 6.55, 1.55)
    box(ax, 7.2, 1.55, 1.25, 0.48, 'Jumping\n(conf <= 94%)', fc=LPURPLE, ec=PURPLE, fs=7)

    ax.text(3.65, 0.92, 'No', fontsize=7.5, color=RED, fontweight='bold')
    arrow(ax, 4.0, 1.08, 4.0, 0.74)

    d3 = plt.Polygon([[4.0, 0.72], [5.45, 0.25], [4.0, -0.22], [2.55, 0.25]], fc=LRED, ec=RED, lw=1.5)
    ax.add_patch(d3)
    ax.text(4.0, 0.25, 'motion_score\n> 8.0 ?', ha='center', va='center', fontsize=7, fontweight='bold', color=NAVY)
    ax.text(5.7, 0.37, 'Yes', fontsize=7.5, color=GREEN, fontweight='bold')
    arrow(ax, 5.45, 0.25, 6.55, 0.25)
    box(ax, 7.2, 0.25, 1.25, 0.48, 'Running\n(conf <= 95%)', fc=LRED, ec=RED, fs=7)

    ax.text(2.15, 0.37, 'No', fontsize=7.5, color=BLUE, fontweight='bold')
    arrow(ax, 2.55, 0.25, 1.65, 0.25)
    box(ax, 1.0, 0.25, 1.25, 0.48, 'Walking\n(conf <= 92%)', fc=SKY, ec=BLUE, fs=7)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig5_calibration.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig6_web_deployment():
    fig, ax = plt.subplots(figsize=(9.5, 3.6))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 3.7)
    ax.axis('off')
    ax.set_title('Flask Web Application & Render Deployment Architecture (webapp/)',
                 fontsize=10.5, fontweight='bold', pad=8, color=NAVY)

    box(ax, 1.2, 2.55, 1.85, 0.7, 'Client Browser\n(HTML5 / CSS3 / JS)', fc=LAMBER, ec=AMBER, fs=7)
    box(ax, 1.2, 1.25, 1.85, 0.7, 'WebRTC Capture\n112x112 @ 300ms', fc=LBLUE, ec=BLUE, fs=7)

    box(ax, 4.1, 2.55, 1.95, 0.7, 'Flask + Gunicorn\n(2 Workers, Port $PORT)', fc=LGREEN, ec=GREEN, fs=7)
    box(ax, 4.1, 1.25, 1.95, 0.7, 'REST Endpoints\n/predict_frame, _video', fc=LGREEN, ec=GREEN, fs=7)

    box(ax, 7.0, 2.55, 1.95, 0.7, 'Motion Predictor\n(predict_from_frames)', fc=LPURPLE, ec=PURPLE, fs=7)
    box(ax, 7.0, 1.25, 1.95, 0.7, 'Heatmap Overlay\n(Gaussian + JET)', fc=LPURPLE, ec=PURPLE, fs=7)

    box(ax, 9.4, 1.9, 1.3, 0.75, 'JSON\nPayload', fc=LRED, ec=RED, fs=7)

    arrow(ax, 1.2, 2.18, 1.2, 1.62)
    arrow(ax, 2.15, 1.25, 3.10, 1.25)
    ax.text(2.62, 1.48, 'Base64\nJPEGs', fontsize=6, ha='center', color=GRAY)
    arrow(ax, 4.1, 1.62, 4.1, 2.18)
    arrow(ax, 5.1, 1.9, 6.0, 1.9)
    arrow(ax, 7.0, 2.18, 7.0, 1.62)
    arrow(ax, 8.0, 1.9, 8.72, 1.9)

    ax.annotate('', xy=(2.15, 2.75), xytext=(8.75, 2.75),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=1.6, linestyle='--'))
    ax.text(5.45, 2.98, 'JSON Response: { label, confidence, heatmap (data:image/jpeg;base64) }',
            fontsize=6.5, ha='center', color=GREEN, fontweight='bold')

    box(ax, 5.2, 0.42, 6.0, 0.42, 'Cloud Deployment: Render.com Free Tier (render.yaml & webapp/Procfile, Python 3.11)',
        fc=LGRAY, ec=GRAY, fs=6.8)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig6_deployment.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig7_multithreaded_live():
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 4.4)
    ax.axis('off')
    ax.set_title('Asynchronous Multithreaded Pipeline in live_predictor.py',
                 fontsize=10.5, fontweight='bold', pad=8, color=NAVY)

    r1 = FancyBboxPatch((0.3, 2.3), 9.6, 1.7, boxstyle="round,pad=0.08",
                        fc='#eff6ff', ec=BLUE, lw=1.5, linestyle='--')
    ax.add_patch(r1)
    ax.text(1.85, 3.82, 'Main Thread (~30 FPS Display Loop)', fontsize=8, fontweight='bold', color=BLUE, ha='center')

    box(ax, 1.3, 3.05, 1.65, 0.75, 'OpenCV CAP_DSHOW\nCapture (640x480)\n& Mirror Flip', fs=6.5, fc=LBLUE)
    box(ax, 3.4, 3.05, 1.65, 0.75, 'Append 112x112 RGB\nto deque(maxlen=16)\n[with Lock]', fs=6.5, fc=LBLUE)
    box(ax, 5.6, 3.05, 1.75, 0.75, 'Blend Latest Heatmap\n(show_cam_on_image\nweight=0.55)', fs=6.5, fc=SKY)
    box(ax, 8.2, 3.05, 2.3, 0.75, 'Render HUD + Side-by-Side\n/ Overlay + Key Events\n([Q], [M], [H])', fs=6.5, fc=LGREEN, ec=GREEN)

    arrow(ax, 2.15, 3.05, 2.55, 3.05)
    arrow(ax, 4.25, 3.05, 4.70, 3.05)
    arrow(ax, 6.50, 3.05, 7.02, 3.05)

    r2 = FancyBboxPatch((0.3, 0.25), 9.6, 1.7, boxstyle="round,pad=0.08",
                        fc=LPURPLE, ec=PURPLE, lw=1.5, linestyle='--')
    ax.add_patch(r2)
    ax.text(2.2, 1.78, 'Background Daemon Thread (inference_worker)', fontsize=8, fontweight='bold', color=PURPLE, ha='center')

    box(ax, 1.4, 1.0, 1.85, 0.75, 'Snapshot 16 Frames\n[with threading.Lock]\n(sleep 0.12s/cycle)', fs=6.5, fc='#ddd6fe', ec=PURPLE)
    box(ax, 3.6, 1.0, 1.75, 0.75, 'Motion Energy Check\n& Simple3DCNN\nForward Pass', fs=6.5, fc='#ddd6fe', ec=PURPLE)
    box(ax, 5.8, 1.0, 1.75, 0.75, '3D Grad-CAM\nTarget: model.conv2\n(16, 112, 112)', fs=6.5, fc=LRED, ec=RED)
    box(ax, 8.2, 1.0, 2.3, 0.75, 'Update Shared State\n(label, conf, probs,\nlatest_heatmap)', fs=6.5, fc=LAMBER, ec=AMBER)

    arrow(ax, 2.35, 1.0, 2.70, 1.0)
    arrow(ax, 4.50, 1.0, 4.90, 1.0)
    arrow(ax, 6.70, 1.0, 7.02, 1.0)

    arrow(ax, 3.4, 2.65, 1.4, 1.40, color=BLUE)
    arrow(ax, 8.2, 1.40, 5.6, 2.65, color=GREEN)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig7_threading.png'), dpi=220, bbox_inches='tight')
    plt.close()


def fig8_param_breakdown():
    """Real parameter count visualization from Simple3DCNN (205,748,740 total)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.6))

    # Subplot 1: Conv & FC2 vs FC1 (log scale bar chart)
    layers = ['conv1\n(w+b)', 'conv2\n(w+b)', 'fc1\n(w+b)', 'fc2\n(w+b)']
    counts = [5248, 221312, 205521152, 1028]
    colors = [BLUE, PURPLE, RED, GREEN]

    bars = ax1.bar(layers, counts, color=colors, edgecolor=NAVY, linewidth=0.8)
    ax1.set_yscale('log')
    ax1.set_ylim(500, 8e8)
    ax1.set_ylabel('Parameter Count (Log Scale)', fontsize=8.5, fontweight='bold', color=NAVY)
    ax1.set_title('Layer-Wise Parameters in Simple3DCNN', fontsize=9.5, fontweight='bold', color=NAVY)
    ax1.grid(axis='y', linestyle='--', alpha=0.4)
    for bar, c in zip(bars, counts):
        ax1.text(bar.get_x() + bar.get_width()/2, c * 1.25, f'{c:,}',
                 ha='center', va='bottom', fontsize=7, fontweight='bold', color=NAVY)

    # Subplot 2: Output Tensor Spatial-Temporal Volume Reduction
    stages = ['Input', 'conv1', 'pool1', 'conv2', 'pool2']
    elements = [3*16*112*112, 64*16*112*112, 64*16*56*56, 128*16*56*56, 128*8*28*28]
    bars2 = ax2.bar(stages, [e/1e6 for e in elements], color=[AMBER, BLUE, SKY, PURPLE, GREEN], edgecolor=NAVY, linewidth=0.8)
    ax2.set_ylabel('Activations per Sample (Millions)', fontsize=8.5, fontweight='bold', color=NAVY)
    ax2.set_title('Feature Map Elements Across Layers (Batch=1)', fontsize=9.5, fontweight='bold', color=NAVY)
    ax2.grid(axis='y', linestyle='--', alpha=0.4)
    for bar, e in zip(bars2, elements):
        ax2.text(bar.get_x() + bar.get_width()/2, (e/1e6) + 0.3, f'{e/1e6:.2f}M',
                 ha='center', va='bottom', fontsize=7, fontweight='bold', color=NAVY)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, 'fig8_params.png'), dpi=220, bbox_inches='tight')
    plt.close()


if __name__ == '__main__':
    fig1_system_architecture()
    fig2_cnn_architecture()
    fig3_gradcam_pipeline()
    fig4_preprocessing()
    fig5_motion_calibration()
    fig6_web_deployment()
    fig7_multithreaded_live()
    fig8_param_breakdown()
    print(f"All 8 figures saved cleanly in: {OUT_DIR}")
