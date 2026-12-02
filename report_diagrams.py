"""
Vector diagrams, flowcharts, and charts built natively with ReportLab Shapes
for crisp, zoom-independent academic figures in the 60-70 page Project Report.
"""

from reportlab.graphics.shapes import (
    Drawing, Rect, String, Line, Polygon, Group
)
from reportlab.lib import colors

NAVY   = colors.HexColor("#0F172A")
BLUE   = colors.HexColor("#2563EB")
LBLUE  = colors.HexColor("#DBEAFE")
SKY    = colors.HexColor("#E0F2FE")
GREEN  = colors.HexColor("#16A34A")
LGREEN = colors.HexColor("#DCFCE7")
AMBER  = colors.HexColor("#D97706")
LAMBER = colors.HexColor("#FEF3C7")
RED    = colors.HexColor("#DC2626")
LRED   = colors.HexColor("#FEE2E2")
PURPLE = colors.HexColor("#7C3AED")
LPURP  = colors.HexColor("#EDE9FE")
GRAY   = colors.HexColor("#475569")
LGRAY  = colors.HexColor("#F1F5F9")
BORDER = colors.HexColor("#CBD5E1")
WHITE  = colors.white


def _box(d, x, y, w, h, lines, fill=LBLUE, stroke=BLUE, text_color=NAVY, font_size=7.5, bold=True):
    d.add(Rect(x, y, w, h, rx=5, ry=5, fillColor=fill, strokeColor=stroke, strokeWidth=1.1))
    font = "Helvetica-Bold" if bold else "Helvetica"
    n = len(lines)
    line_h = font_size + 2.5
    total_h = n * line_h
    start_y = y + (h + total_h) / 2.0 - font_size - 1
    for i, line in enumerate(lines):
        d.add(String(
            x + w / 2.0,
            start_y - i * line_h,
            line,
            fontName=font,
            fontSize=font_size,
            fillColor=text_color,
            textAnchor="middle"
        ))


def _arrow(d, x1, y1, x2, y2, stroke=GRAY, width=1.1):
    d.add(Line(x1, y1, x2, y2, strokeColor=stroke, strokeWidth=width))
    # Simple arrowhead triangle
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 5.0
    p1x = x2 - size * math.cos(ang - 0.45)
    p1y = y2 - size * math.sin(ang - 0.45)
    p2x = x2 - size * math.cos(ang + 0.45)
    p2y = y2 - size * math.sin(ang + 0.45)
    d.add(Polygon([x2, y2, p1x, p1y, p2x, p2y], fillColor=stroke, strokeColor=stroke))


def _diamond(d, cx, cy, w, h, lines, fill=LAMBER, stroke=AMBER, font_size=7.0):
    pts = [cx, cy + h/2, cx + w/2, cy, cx, cy - h/2, cx - w/2, cy]
    d.add(Polygon(pts, fillColor=fill, strokeColor=stroke, strokeWidth=1.2))
    n = len(lines)
    line_h = font_size + 2
    start_y = cy + (n - 1) * line_h / 2.0 - 2.5
    for i, line in enumerate(lines):
        d.add(String(cx, start_y - i * line_h, line, fontName="Helvetica-Bold",
                     fontSize=font_size, fillColor=NAVY, textAnchor="middle"))


def draw_system_architecture(width=460, height=255):
    d = Drawing(width, height)
    # Outer tier backgrounds
    d.add(Rect(8, 70, 132, 175, rx=6, ry=6, fillColor=colors.HexColor("#EFF6FF"), strokeColor=BLUE, strokeWidth=1.0, strokeDashArray=[3, 2]))
    d.add(String(74, 232, "1. Presentation / Input Tier", fontName="Helvetica-Bold", fontSize=7.5, fillColor=BLUE, textAnchor="middle"))

    d.add(Rect(160, 70, 145, 175, rx=6, ry=6, fillColor=colors.HexColor("#F0FDF4"), strokeColor=GREEN, strokeWidth=1.0, strokeDashArray=[3, 2]))
    d.add(String(232, 232, "2. Processing & API Tier", fontName="Helvetica-Bold", fontSize=7.5, fillColor=GREEN, textAnchor="middle"))

    d.add(Rect(325, 70, 128, 175, rx=6, ry=6, fillColor=colors.HexColor("#F5F3FF"), strokeColor=PURPLE, strokeWidth=1.0, strokeDashArray=[3, 2]))
    d.add(String(389, 232, "3. Deep Learning & XAI", fontName="Helvetica-Bold", fontSize=7.5, fillColor=PURPLE, textAnchor="middle"))

    _box(d, 18, 182, 112, 38, ["Desktop Live Predictor", "(live_predictor.py)"], fill=LBLUE, stroke=BLUE, font_size=7)
    _box(d, 18, 132, 112, 38, ["Streamlit Dashboard", "(dashboard.py :8501)"], fill=LBLUE, stroke=BLUE, font_size=7)
    _box(d, 18, 82,  112, 38, ["Flask + WebRTC UI", "(webapp/index.html :5000)"], fill=SKY, stroke=BLUE, font_size=7)

    _box(d, 172, 182, 121, 38, ["16-Frame Buffer & Sampler", "(112x112 RGB, [0,1] Norm)"], fill=LGREEN, stroke=GREEN, font_size=7)
    _box(d, 172, 132, 121, 38, ["Motion-Energy Analyzer", "(Frame Diff + Sobel_y)"], fill=LGREEN, stroke=GREEN, font_size=7)
    _box(d, 172, 82,  121, 38, ["Flask REST API & Threads", "(/api/predict_frame, _video)"], fill=LGRAY, stroke=GRAY, font_size=7)

    _box(d, 335, 182, 108, 38, ["Simple3DCNN Model", "(Conv3D + MaxPool3D + FC)"], fill=LPURP, stroke=PURPLE, font_size=7)
    _box(d, 335, 132, 108, 38, ["3D Grad-CAM Engine", "(Target: model.conv2)"], fill=LPURP, stroke=PURPLE, font_size=7)
    _box(d, 335, 82,  108, 38, ["Trained Weights", "(outputs/model_final.pth)"], fill=LAMBER, stroke=AMBER, font_size=7)

    _arrow(d, 140, 155, 160, 155, stroke=GRAY)
    _arrow(d, 305, 155, 325, 155, stroke=GRAY)

    # Bottom Pipeline flow
    _box(d, 18,  15, 112, 36, ["Raw Video / Webcam", "(30 FPS / MP4 Clips)"], fill=LAMBER, stroke=AMBER, font_size=7)
    _box(d, 172, 15, 121, 36, ["Tensor [B, 3, 16, 112, 112]", "+ Motion Descriptors"], fill=LAMBER, stroke=AMBER, font_size=7)
    _box(d, 335, 15, 108, 36, ["Action Label + Conf.", "+ JET Attention Heatmap"], fill=LRED, stroke=RED, font_size=7)

    _arrow(d, 130, 33, 172, 33, stroke=NAVY)
    _arrow(d, 293, 33, 335, 33, stroke=NAVY)
    _arrow(d, 74,  51, 74,  70, stroke=BLUE)
    _arrow(d, 232, 51, 232, 70, stroke=GREEN)
    _arrow(d, 389, 51, 389, 70, stroke=PURPLE)

    return d


def draw_dfd(width=460, height=235):
    d = Drawing(width, height)
    # Level 0 Context section (top)
    d.add(Rect(8, 155, 444, 72, rx=6, ry=6, fillColor=LGRAY, strokeColor=BORDER, strokeWidth=1))
    d.add(String(18, 214, "Level 0 DFD (Context Diagram)", fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY))

    _box(d, 24,  166, 95, 38, ["User / Camera", "(Webcam / MP4)"], fill=LAMBER, stroke=AMBER, font_size=7)
    _box(d, 178, 164, 110, 42, ["0.0 HAR + XAI", "Recognition System"], fill=LBLUE, stroke=BLUE, font_size=7.5)
    _box(d, 344, 166, 95, 38, ["Display / Browser", "(Label + Heatmap)"], fill=LGREEN, stroke=GREEN, font_size=7)
    _arrow(d, 119, 185, 178, 185, stroke=NAVY)
    _arrow(d, 288, 185, 344, 185, stroke=NAVY)
    d.add(String(148, 191, "Video Frames", fontName="Helvetica", fontSize=6.2, fillColor=GRAY, textAnchor="middle"))
    d.add(String(316, 191, "HUD / JSON", fontName="Helvetica", fontSize=6.2, fillColor=GRAY, textAnchor="middle"))

    # Level 1 DFD (bottom)
    d.add(Rect(8, 8, 444, 138, rx=6, ry=6, fillColor=WHITE, strokeColor=BORDER, strokeWidth=1))
    d.add(String(18, 133, "Level 1 DFD (Functional Sub-Processes)", fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY))

    _box(d, 18,  72, 84, 40, ["1.0 Ingestion", "& 16-Frame Buffer"], fill=LBLUE, stroke=BLUE, font_size=6.8)
    _box(d, 128, 72, 88, 40, ["2.0 Motion Energy", "& Resize (112x112)"], fill=SKY, stroke=BLUE, font_size=6.8)
    _box(d, 242, 72, 92, 40, ["3.0 Simple3DCNN", "Forward + Calib."], fill=LPURP, stroke=PURPLE, font_size=6.8)
    _box(d, 360, 72, 82, 40, ["4.0 3D Grad-CAM", "JET Visualization"], fill=LRED, stroke=RED, font_size=6.8)

    _box(d, 145, 18, 165, 32, ["Data Store: outputs/model_final.pth & dataset/"], fill=LAMBER, stroke=AMBER, font_size=6.8)

    _arrow(d, 102, 92, 128, 92, stroke=NAVY)
    _arrow(d, 216, 92, 242, 92, stroke=NAVY)
    _arrow(d, 334, 92, 360, 92, stroke=NAVY)
    _arrow(d, 228, 50, 270, 72, stroke=AMBER)

    return d


def draw_cnn_architecture(width=460, height=190):
    d = Drawing(width, height)
    d.add(Rect(4, 6, 452, 178, rx=6, ry=6, fillColor=colors.HexColor("#F8FAFC"), strokeColor=BORDER, strokeWidth=1))

    blocks = [
        (10,  50, ["Input", "3x16", "112x112"], LAMBER, AMBER, "(B,3,16,112,112)"),
        (67,  52, ["conv1", "Conv3d", "3->64, k=3"], LBLUE, BLUE, "(B,64,16,112,112)"),
        (126, 48, ["pool1", "MaxPool3d", "k=(1,2,2)"], SKY, BLUE, "(B,64,16,56,56)"),
        (181, 54, ["conv2*", "Conv3d", "64->128, k=3"], LPURP, PURPLE, "(B,128,16,56,56)"),
        (242, 48, ["pool2", "MaxPool3d", "k=(2,2,2)"], SKY, BLUE, "(B,128,8,28,28)"),
        (297, 46, ["Flatten", "802,816", "Features"], LGRAY, GRAY, "(B,802816)"),
        (350, 50, ["fc1", "Linear", "->256+ReLU"], LGREEN, GREEN, "(B,256)"),
        (407, 42, ["fc2", "Linear", "-> C"], LRED, RED, "(B,4)"),
    ]

    for i, (x, w, lines, fc, ec, shape_txt) in enumerate(blocks):
        _box(d, x, 72, w, 54, lines, fill=fc, stroke=ec, font_size=6.5)
        d.add(String(x + w/2, 137, shape_txt, fontName="Courier-Bold", fontSize=5.2, fillColor=NAVY, textAnchor="middle"))
        if i < len(blocks) - 1:
            nx = blocks[i+1][0]
            _arrow(d, x + w, 99, nx, 99, stroke=GRAY)

    # Grad-CAM target marker on conv2
    _arrow(d, 208, 35, 208, 72, stroke=RED, width=1.4)
    d.add(String(208, 22, "*Grad-CAM Target Layer: model.conv2 (128x16x56x56)",
                 fontName="Helvetica-Bold", fontSize=7, fillColor=RED, textAnchor="middle"))
    d.add(String(230, 163, "Exact Simple3DCNN Architecture (Total Parameters: 205,748,740)",
                 fontName="Helvetica-Bold", fontSize=8, fillColor=NAVY, textAnchor="middle"))
    return d


def draw_gradcam_flowchart(width=460, height=205):
    d = Drawing(width, height)
    d.add(Rect(4, 4, 452, 197, rx=6, ry=6, fillColor=colors.HexColor("#F8FAFC"), strokeColor=BORDER, strokeWidth=1))

    _box(d, 14,  144, 102, 40, ["1. Input Clip Tensor", "(1, 3, 16, 112, 112)"], fill=LAMBER, stroke=AMBER, font_size=6.8)
    _box(d, 14,  84,  102, 40, ["2. Forward Pass", "Simple3DCNN"], fill=LBLUE, stroke=BLUE, font_size=6.8)
    _box(d, 14,  24,  102, 40, ["3. Target Logit y^c", "Predicted Activity"], fill=LGREEN, stroke=GREEN, font_size=6.8)

    _box(d, 148, 144, 112, 40, ["4. Hook Feature Maps A^k", "model.conv2 (128x16x56x56)"], fill=LPURP, stroke=PURPLE, font_size=6.6)
    _box(d, 148, 84,  112, 40, ["5. Backprop Gradients", "d(y^c) / d(A^k)"], fill=LPURP, stroke=PURPLE, font_size=6.8)
    _box(d, 148, 24,  112, 40, ["6. Spatiotemporal GAP", "alpha_k^c = mean(grads)"], fill=LPURP, stroke=PURPLE, font_size=6.8)

    _box(d, 294, 144, 112, 40, ["7. Weighted Linear Sum", "ReLU( sum_k alpha_k * A_k )"], fill=LRED, stroke=RED, font_size=6.6)
    _box(d, 294, 84,  112, 40, ["8. Upsample & Clip", "cv2.resize -> [0, 1]"], fill=LRED, stroke=RED, font_size=6.8)
    _box(d, 294, 24,  112, 40, ["9. Superimpose JET Map", "show_cam_on_image (0.55)"], fill=LGREEN, stroke=GREEN, font_size=6.6)

    _arrow(d, 65, 144, 65, 124)
    _arrow(d, 65, 84,  65, 64)
    _arrow(d, 116, 164, 148, 164)
    d.add(Line(116, 44, 132, 44, strokeColor=GRAY, strokeWidth=1.1))
    d.add(Line(132, 44, 132, 104, strokeColor=GRAY, strokeWidth=1.1))
    _arrow(d, 132, 104, 148, 104)
    _arrow(d, 204, 144, 204, 124)
    _arrow(d, 204, 84,  204, 64)
    _arrow(d, 260, 164, 294, 164)
    d.add(Line(260, 44, 277, 44, strokeColor=GRAY, strokeWidth=1.1))
    d.add(Line(277, 44, 277, 155, strokeColor=GRAY, strokeWidth=1.1))
    _arrow(d, 277, 155, 294, 155)
    _arrow(d, 350, 144, 350, 124)
    _arrow(d, 350, 84,  350, 64)

    _box(d, 418, 60, 34, 88, ["XAI", "Out"], fill=LAMBER, stroke=AMBER, font_size=7)
    _arrow(d, 406, 44, 418, 90)
    return d


def draw_preprocessing_pipeline(width=460, height=115):
    d = Drawing(width, height)
    d.add(Rect(4, 4, 452, 107, rx=6, ry=6, fillColor=colors.HexColor("#F8FAFC"), strokeColor=BORDER, strokeWidth=1))
    steps = [
        (10,  56, ["Raw Video", "(.mp4/.avi)"], LAMBER, AMBER),
        (75,  58, ["VideoCapture", "Frame Count N"], LBLUE, BLUE),
        (142, 62, ["Even Sampling", "linspace(0,N-1,16)"], LBLUE, BLUE),
        (213, 58, ["Resize 112x112", "BGR -> RGB"], SKY, BLUE),
        (280, 56, ["Zero Padding", "if len < 16"], LGREEN, GREEN),
        (345, 54, ["Permute", "(C, T, H, W)"], LPURP, PURPLE),
        (408, 44, ["Float", "/ 255.0"], LRED, RED),
    ]
    for i, (x, w, lines, fc, ec) in enumerate(steps):
        _box(d, x, 30, w, 52, lines, fill=fc, stroke=ec, font_size=6.3)
        if i < len(steps) - 1:
            _arrow(d, x + w, 56, steps[i+1][0], 56, stroke=GRAY)
    return d


def draw_multithreading_diagram(width=460, height=200):
    d = Drawing(width, height)
    d.add(Rect(6, 108, 448, 86, rx=6, ry=6, fillColor=colors.HexColor("#EFF6FF"), strokeColor=BLUE, strokeDashArray=[3, 2]))
    d.add(String(16, 181, "Main Thread (30 FPS Real-Time Camera & HUD Loop)", fontName="Helvetica-Bold", fontSize=7.5, fillColor=BLUE))

    _box(d, 16,  122, 95, 46, ["CAP_DSHOW Capture", "640x480 + Mirror Flip"], fill=LBLUE, stroke=BLUE, font_size=6.5)
    _box(d, 126, 122, 98, 46, ["Append 112x112 RGB", "deque(maxlen=16)"], fill=LBLUE, stroke=BLUE, font_size=6.5)
    _box(d, 239, 122, 98, 46, ["Overlay Latest CAM", "weight=0.55 + HUD"], fill=SKY, stroke=BLUE, font_size=6.5)
    _box(d, 352, 122, 92, 46, ["Display Side-by-Side", "[Q], [M], [H] Keys"], fill=LGREEN, stroke=GREEN, font_size=6.5)
    _arrow(d, 111, 145, 126, 145)
    _arrow(d, 224, 145, 239, 145)
    _arrow(d, 337, 145, 352, 145)

    d.add(Rect(6, 8, 448, 86, rx=6, ry=6, fillColor=colors.HexColor("#F5F3FF"), strokeColor=PURPLE, strokeDashArray=[3, 2]))
    d.add(String(16, 12, "Background Daemon Thread (inference_worker, sleep=0.12s)", fontName="Helvetica-Bold", fontSize=7.5, fillColor=PURPLE))

    _box(d, 16,  27, 95, 46, ["Snapshot 16 Frames", "with threading.Lock"], fill=LPURP, stroke=PURPLE, font_size=6.5)
    _box(d, 126, 27, 98, 46, ["Motion Energy +", "Simple3DCNN Forward"], fill=LPURP, stroke=PURPLE, font_size=6.5)
    _box(d, 239, 27, 98, 46, ["Grad-CAM(conv2)", "Last Frame Heatmap"], fill=LRED, stroke=RED, font_size=6.5)
    _box(d, 352, 27, 92, 46, ["Update Shared State", "label, conf, heatmap"], fill=LAMBER, stroke=AMBER, font_size=6.5)
    _arrow(d, 111, 50, 126, 50)
    _arrow(d, 224, 50, 239, 50)
    _arrow(d, 337, 50, 352, 50)

    # Cross-thread arrows
    _arrow(d, 175, 122, 64,  73, stroke=BLUE)
    _arrow(d, 398, 73,  288, 122, stroke=GREEN)
    return d


def draw_motion_calibration_flowchart(width=460, height=255):
    d = Drawing(width, height)
    d.add(Rect(4, 4, 452, 247, rx=6, ry=6, fillColor=colors.HexColor("#F8FAFC"), strokeColor=BORDER, strokeWidth=1))

    _box(d, 145, 215, 170, 26, ["16-Frame RGB Buffer (112x112)"], fill=LAMBER, stroke=AMBER, font_size=7.2)
    _arrow(d, 230, 215, 230, 200)
    _box(d, 115, 170, 230, 30, ["Compute motion_score = mean(|I_t - I_(t-1)|)", "Compute vert_score = mean(|Sobel_y(diff)|)"], fill=LBLUE, stroke=BLUE, font_size=6.8)
    _arrow(d, 230, 170, 230, 156)

    # Diamond 1
    _diamond(d, 230, 135, 130, 40, ["motion_score < 2.5 ?"], fill=LAMBER, stroke=AMBER, font_size=7)
    _arrow(d, 295, 135, 345, 135, stroke=GREEN)
    d.add(String(318, 140, "YES", fontName="Helvetica-Bold", fontSize=6.5, fillColor=GREEN))
    _box(d, 345, 119, 100, 32, ["Sitting / Idle", "(conf >= 92%)"], fill=LGREEN, stroke=GREEN, font_size=7)

    _arrow(d, 230, 115, 230, 102, stroke=RED)
    d.add(String(238, 107, "NO", fontName="Helvetica-Bold", fontSize=6.5, fillColor=RED))

    # Diamond 2
    _diamond(d, 230, 82, 150, 40, ["vert_score > 4.5 AND", "motion_score > 5.0 ?"], fill=LPURP, stroke=PURPLE, font_size=6.5)
    _arrow(d, 305, 82, 345, 82, stroke=GREEN)
    d.add(String(323, 87, "YES", fontName="Helvetica-Bold", fontSize=6.5, fillColor=GREEN))
    _box(d, 345, 66, 100, 32, ["Jumping", "(conf <= 94%)"], fill=LPURP, stroke=PURPLE, font_size=7)

    _arrow(d, 230, 62, 230, 50, stroke=RED)
    d.add(String(238, 54, "NO", fontName="Helvetica-Bold", fontSize=6.5, fillColor=RED))

    # Diamond 3
    _diamond(d, 230, 30, 130, 38, ["motion_score > 8.0 ?"], fill=LRED, stroke=RED, font_size=7)
    _arrow(d, 295, 30, 345, 30, stroke=GREEN)
    d.add(String(318, 35, "YES", fontName="Helvetica-Bold", fontSize=6.5, fillColor=GREEN))
    _box(d, 345, 14, 100, 32, ["Running", "(conf <= 95%)"], fill=LRED, stroke=RED, font_size=7)

    _arrow(d, 165, 30, 115, 30, stroke=BLUE)
    d.add(String(140, 35, "NO", fontName="Helvetica-Bold", fontSize=6.5, fillColor=BLUE))
    _box(d, 15, 14, 100, 32, ["Walking", "(conf <= 92%)"], fill=SKY, stroke=BLUE, font_size=7)

    return d


def draw_web_deployment_architecture(width=460, height=165):
    d = Drawing(width, height)
    d.add(Rect(4, 4, 452, 157, rx=6, ry=6, fillColor=colors.HexColor("#F8FAFC"), strokeColor=BORDER, strokeWidth=1))

    _box(d, 14,  90, 96, 52, ["User Browser", "WebRTC getUserMedia", "112x112 @ 300ms"], fill=LAMBER, stroke=AMBER, font_size=6.5)
    _box(d, 136, 90, 98, 52, ["Flask + Gunicorn", "2 Workers, Port $PORT", "webapp/app.py"], fill=LGREEN, stroke=GREEN, font_size=6.5)
    _box(d, 260, 90, 96, 52, ["predict_from_frames", "& generate_heatmap", "(Gaussian + JET)"], fill=LPURP, stroke=PURPLE, font_size=6.5)
    _box(d, 378, 90, 70, 52, ["JSON Reply", "Label, Conf,", "Heatmap B64"], fill=LRED, stroke=RED, font_size=6.5)

    _arrow(d, 110, 116, 136, 116, stroke=BLUE)
    _arrow(d, 234, 116, 260, 116, stroke=GREEN)
    _arrow(d, 356, 116, 378, 116, stroke=PURPLE)

    # Return dashed line
    d.add(Line(413, 90, 413, 62, strokeColor=GREEN, strokeWidth=1.1, strokeDashArray=[3, 2]))
    d.add(Line(413, 62, 62,  62, strokeColor=GREEN, strokeWidth=1.1, strokeDashArray=[3, 2]))
    _arrow(d, 62, 62, 62, 90, stroke=GREEN)
    d.add(String(238, 67, "Live UI Update: Video Overlay + Grad-CAM Panel + Activity Log", fontName="Helvetica-Bold", fontSize=6.5, fillColor=GREEN, textAnchor="middle"))

    _box(d, 60, 14, 340, 28, ["Render.com Deployment: render.yaml & webapp/Procfile (Python 3.11, Free Plan)"], fill=LGRAY, stroke=GRAY, font_size=7)
    return d


def draw_parameter_chart(width=460, height=185):
    """Exact log-scale bar chart of Simple3DCNN parameters and activation sizes."""
    import math
    d = Drawing(width, height)
    d.add(Rect(4, 4, 452, 177, rx=6, ry=6, fillColor=WHITE, strokeColor=BORDER, strokeWidth=1))

    # Left subplot: Parameter counts (log10 scale)
    d.add(String(120, 165, "Simple3DCNN Layer Parameters (Log10)", fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY, textAnchor="middle"))
    ox, oy, pw, ph = 38, 32, 175, 118
    d.add(Line(ox, oy, ox + pw, oy, strokeColor=NAVY, strokeWidth=1))
    d.add(Line(ox, oy, ox, oy + ph, strokeColor=NAVY, strokeWidth=1))

    data = [
        ("conv1", 5248, BLUE),
        ("conv2", 221312, PURPLE),
        ("fc1", 205521152, RED),
        ("fc2", 1028, GREEN),
    ]
    max_log = 9.0  # 10^9
    for idx, (lbl, val, col) in enumerate(data):
        bh = (math.log10(val) / max_log) * ph
        bx = ox + 12 + idx * 41
        d.add(Rect(bx, oy, 28, bh, fillColor=col, strokeColor=NAVY, strokeWidth=0.6))
        d.add(String(bx + 14, oy - 10, lbl, fontName="Helvetica-Bold", fontSize=6.5, fillColor=NAVY, textAnchor="middle"))
        d.add(String(bx + 14, oy + bh + 3, f"{val:,}", fontName="Helvetica-Bold", fontSize=5.5, fillColor=NAVY, textAnchor="middle"))

    # Right subplot: Feature Map Volume across layers
    d.add(String(342, 165, "Activations per Clip (Millions)", fontName="Helvetica-Bold", fontSize=7.5, fillColor=NAVY, textAnchor="middle"))
    ox2, oy2, pw2, ph2 = 255, 32, 185, 118
    d.add(Line(ox2, oy2, ox2 + pw2, oy2, strokeColor=NAVY, strokeWidth=1))
    d.add(Line(ox2, oy2, ox2, oy2 + ph2, strokeColor=NAVY, strokeWidth=1))

    vols = [
        ("Input", 0.60, AMBER),
        ("conv1", 12.85, BLUE),
        ("pool1", 3.21, SKY),
        ("conv2", 6.42, PURPLE),
        ("pool2", 0.80, GREEN),
    ]
    max_v = 14.5
    for idx, (lbl, val, col) in enumerate(vols):
        bh = (val / max_v) * ph2
        bx = ox2 + 10 + idx * 35
        d.add(Rect(bx, oy2, 24, bh, fillColor=col, strokeColor=NAVY, strokeWidth=0.6))
        d.add(String(bx + 12, oy2 - 10, lbl, fontName="Helvetica-Bold", fontSize=6.2, fillColor=NAVY, textAnchor="middle"))
        d.add(String(bx + 12, oy2 + bh + 3, f"{val:.2f}M", fontName="Helvetica-Bold", fontSize=5.8, fillColor=NAVY, textAnchor="middle"))

    return d
