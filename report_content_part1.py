"""
Report Content Part 1: Front Matter + Chapters 1 through 4.
"""

from reportlab.platypus import (
    Paragraph, Spacer, PageBreak, NextPageTemplate, Table, TableStyle, KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.units import inch
from reportlab.lib import colors
from report_styles import (
    NAVY, BLUE, BORDER, make_table, add_chapter_heading
)
import report_diagrams as diag


def p(text, style):
    return Paragraph(text, style)


def build_front_matter(story, styles):
    # ── PAGE 1: COVER PAGE ───────────────────────────────────────────────
    story.append(Spacer(1, 0.25 * inch))
    story.append(p("VISVESVARAYA TECHNOLOGICAL UNIVERSITY, BELAGAVI", styles["CoverCollege"]))
    story.append(Spacer(1, 4))
    story.append(p("GURU NANAK DEV ENGINEERING COLLEGE, BIDAR", styles["CoverCollege"]))
    story.append(p("Department of Artificial Intelligence and Machine Learning (AI & ML)", styles["CoverDept"]))
    story.append(Spacer(1, 0.22 * inch))
    story.append(p("A Major Project Report on", styles["CoverSub"]))
    story.append(Spacer(1, 6))
    story.append(p(
        "SPATIOTEMPORAL EXPLAINABLE HUMAN ACTIVITY RECOGNITION<br/>"
        "USING 3D CONVOLUTIONAL NEURAL NETWORKS AND GRAD-CAM",
        styles["CoverTitle"]
    ))
    story.append(Spacer(1, 0.18 * inch))
    story.append(p(
        "Submitted in partial fulfillment of the requirements for the award of the degree of<br/>"
        "<b>BACHELOR OF ENGINEERING</b><br/>in<br/>"
        "<b>ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING</b>",
        styles["CoverBody"]
    ))
    story.append(Spacer(1, 0.30 * inch))
    story.append(p("<b>Submitted By</b>", styles["CoverBold"]))
    story.append(Spacer(1, 8))

    team_tbl = Table([
        ["Nitin Pandre", "Team Member"],
        ["Sachin Tamballe", "Team Member"],
        ["Vinayak Budnoor", "Team Member"],
        ["Prashanth Levadi", "Team Member"],
    ], colWidths=[2.6 * inch, 1.8 * inch])
    team_tbl.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Times-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Times-Roman"),
        ("FONTSIZE", (0, 0), (-1, -1), 12),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(team_tbl)
    story.append(Spacer(1, 0.35 * inch))
    story.append(p("<b>Under the Guidance of</b>", styles["CoverBold"]))
    story.append(Spacer(1, 4))
    story.append(p("Prof. Rony Preetam Prakash", styles["CoverBold"]))
    story.append(p("Department of Artificial Intelligence and Machine Learning<br/>Guru Nanak Dev Engineering College, Bidar", styles["CoverBody"]))
    story.append(Spacer(1, 0.40 * inch))
    story.append(p("<b>Academic Year 2026 - 2027</b>", styles["CoverBold"]))

    # ── PAGE 2: CERTIFICATE ──────────────────────────────────────────────
    story.append(NextPageTemplate("Front"))
    story.append(PageBreak())
    story.append(p("GURU NANAK DEV ENGINEERING COLLEGE, BIDAR", styles["CoverCollege"]))
    story.append(p("Department of Artificial Intelligence and Machine Learning", styles["CoverDept"]))
    story.append(Spacer(1, 10))
    story.append(p("CERTIFICATE", styles["FrontHeading"]))
    story.append(Spacer(1, 10))
    story.append(p(
        "Certified that the Major Project work entitled <b>\"Spatiotemporal Explainable Human Activity "
        "Recognition using 3D Convolutional Neural Networks and Grad-CAM\"</b> is a bonafide work "
        "carried out by <b>Nitin Pandre</b>, <b>Sachin Tamballe</b>, <b>Vinayak Budnoor</b>, and "
        "<b>Prashanth Levadi</b> in partial fulfillment for the award of Bachelor of Engineering in "
        "<b>Artificial Intelligence and Machine Learning</b> of Visvesvaraya Technological University, "
        "Belagavi, during the academic year 2026-2027.",
        styles["Body"]
    ))
    story.append(Spacer(1, 8))
    story.append(p(
        "It is certified that all corrections and suggestions indicated during internal assessments "
        "have been incorporated into the report. The project report has been approved as it satisfies "
        "the academic requirements in respect of the Major Project work prescribed for the said degree.",
        styles["Body"]
    ))
    story.append(Spacer(1, 0.9 * inch))

    sig_tbl = Table([
        ["_________________________", "_________________________"],
        ["Signature of the Guide", "Signature of the HOD"],
        ["Prof. Rony Preetam Prakash", "Head of Department (AI & ML)"],
        ["Dept. of AI & ML, GNDEC Bidar", "GNDEC Bidar"],
    ], colWidths=[3.1 * inch, 3.1 * inch])
    sig_tbl.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 1), "Times-Bold"),
        ("FONTNAME", (0, 2), (-1, -1), "Times-Roman"),
        ("FONTSIZE", (0, 0), (-1, -1), 10.5),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(sig_tbl)
    story.append(Spacer(1, 0.7 * inch))
    story.append(p("<b>External Viva-Voce Examination</b>", styles["CoverBold"]))
    story.append(Spacer(1, 0.35 * inch))
    ex_tbl = Table([
        ["Name of the Examiners", "Signature with Date"],
        ["1. ___________________________", "___________________________"],
        ["2. ___________________________", "___________________________"],
    ], colWidths=[3.1 * inch, 3.1 * inch])
    ex_tbl.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Times-Roman"),
        ("FONTSIZE", (0, 0), (-1, -1), 10.5),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(ex_tbl)

    # ── PAGE 3: DECLARATION ──────────────────────────────────────────────
    story.append(PageBreak())
    story.append(p("DECLARATION", styles["FrontHeading"]))
    story.append(Spacer(1, 12))
    story.append(p(
        "We, <b>Nitin Pandre</b>, <b>Sachin Tamballe</b>, <b>Vinayak Budnoor</b>, and "
        "<b>Prashanth Levadi</b>, students of the Department of Artificial Intelligence and Machine "
        "Learning, Guru Nanak Dev Engineering College, Bidar, hereby declare that the project work "
        "titled <b>\"Spatiotemporal Explainable Human Activity Recognition using 3D Convolutional "
        "Neural Networks and Grad-CAM\"</b> is an original record of work carried out by us under "
        "the supervision and guidance of <b>Prof. Rony Preetam Prakash</b>.",
        styles["Body"]
    ))
    story.append(p(
        "We further declare that the contents, source code implementations, system designs, "
        "and evaluation observations documented in this report have not been submitted in part "
        "or in full to any other university or institution for the award of any degree or diploma.",
        styles["Body"]
    ))
    story.append(Spacer(1, 0.8 * inch))
    decl_tbl = Table([
        ["Place: Bidar", "Nitin Pandre"],
        ["Date: ____________", "Sachin Tamballe"],
        ["", "Vinayak Budnoor"],
        ["", "Prashanth Levadi"],
    ], colWidths=[3.0 * inch, 3.0 * inch])
    decl_tbl.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Times-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 11),
        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(decl_tbl)

    # ── PAGE 4: ACKNOWLEDGEMENT ──────────────────────────────────────────
    story.append(PageBreak())
    story.append(p("ACKNOWLEDGEMENT", styles["FrontHeading"]))
    story.append(Spacer(1, 10))
    story.append(p(
        "The successful completion of any technical endeavor depends heavily on the timely "
        "guidance, constructive feedback, and institutional support provided throughout its execution. "
        "We take this opportunity to express our sincere gratitude to everyone who contributed to "
        "the realization of this Major Project.",
        styles["Body"]
    ))
    story.append(p(
        "First and foremost, we express our deepest thanks to our project guide, <b>Prof. Rony "
        "Preetam Prakash</b>, Department of Artificial Intelligence and Machine Learning, Guru Nanak "
        "Dev Engineering College, Bidar, for his continuous encouragement, technical insights, and "
        "patient mentoring at every stage—from problem formulation and 3D-CNN model design to "
        "explainable Grad-CAM visualization and real-time web deployment.",
        styles["Body"]
    ))
    story.append(p(
        "We are grateful to the Head of the Department of Artificial Intelligence and Machine "
        "Learning and all faculty members for fostering an academic environment conducive to "
        "research in deep learning and computer vision. We also thank the Principal and Management "
        "of Guru Nanak Dev Engineering College, Bidar, for providing the computing infrastructure "
        "and academic resources necessary for this work.",
        styles["Body"]
    ))
    story.append(p(
        "Finally, we thank our families and peers for their constant moral support, constructive "
        "critiques during testing sessions, and encouragement throughout our undergraduate journey.",
        styles["Body"]
    ))
    story.append(Spacer(1, 0.5 * inch))
    story.append(p("<b>Nitin Pandre, Sachin Tamballe, Vinayak Budnoor, Prashanth Levadi</b>", styles["CoverBold"]))

    # ── PAGE 5: ABSTRACT ─────────────────────────────────────────────────
    story.append(PageBreak())
    story.append(p("ABSTRACT", styles["FrontHeading"]))
    story.append(p(
        "Human Activity Recognition (HAR) from unconstrained video streams is a foundational "
        "problem in computer vision, underpinning intelligent surveillance, patient and elderly "
        "monitoring, sports biomechanics, and natural human-computer interaction. Traditional "
        "two-dimensional convolutional neural networks (2D-CNNs) operate on isolated spatial frames, "
        "discarding the temporal motion cues required to distinguish dynamic activities from static "
        "postures. Conversely, multi-stream optical-flow networks and large video transformers "
        "impose heavy computational overhead that hinders real-time execution on commodity CPU hardware.",
        styles["Body"]
    ))
    story.append(p(
        "This project presents an end-to-end, lightweight, and explainable spatiotemporal HAR "
        "system built around a custom Three-Dimensional Convolutional Neural Network (<b>Simple3DCNN</b>) "
        "and 3D Gradient-weighted Class Activation Mapping (<b>Grad-CAM</b>). The PyTorch model "
        "processes standardized 16-frame RGB video clips of tensor shape <i>(Batch, 3, 16, 112, 112)</i> "
        "through two volumetric 3D convolutional layers (64 and 128 filters with 3x3x3 kernels) "
        "interleaved with asymmetric and isotropic 3D max-pooling layers, followed by dense linear "
        "classification layers targeting four primary human actions: <i>Jumping</i>, <i>Running</i>, "
        "<i>Sitting / Idle</i>, and <i>Walking</i>.",
        styles["Body"]
    ))
    story.append(p(
        "To resolve the 'black-box' opacity of deep neural predictions, Grad-CAM hooks directly "
        "into the second 3D convolutional layer (<code>model.conv2</code>) to backpropagate class-logit "
        "gradients and produce spatiotemporal attention heatmaps overlaid via OpenCV JET colormapping. "
        "To address real-time webcam deployment challenges on CPU systems—specifically preventing "
        "minor camera sensor jitter during seated desk use from triggering false dynamic-action "
        "predictions—the system integrates an asynchronous multithreaded inference engine paired "
        "with a Motion-Energy Calibration analyzer based on mean inter-frame pixel differences and "
        "vertical Sobel gradients.",
        styles["Body"]
    ))
    story.append(p(
        "Furthermore, the solution is delivered across three practical interfaces: (1) a high-speed "
        "native OpenCV desktop predictor (<code>live_predictor.py</code>) with side-by-side Grad-CAM "
        "HUD rendering, (2) an interactive Streamlit analytics dashboard (<code>dashboard.py</code>) "
        "supporting live camera feeds and batch video processing, and (3) a production-ready Flask "
        "web application (<code>webapp/app.py</code>) featuring browser-side WebRTC camera capture, "
        "video upload analysis, live motion-energy heatmaps, and cloud deployment configuration for Render.",
        styles["Body"]
    ))
    story.append(Spacer(1, 8))
    story.append(p(
        "<b>Keywords:</b> Human Activity Recognition, 3D Convolutional Neural Network (3D-CNN), "
        "Grad-CAM, Explainable AI (XAI), Spatiotemporal Deep Learning, Real-Time Webcam Inference, "
        "Motion-Energy Calibration, PyTorch, OpenCV, Flask, WebRTC.",
        styles["Body"]
    ))

    # ── PAGES 6-7: TABLE OF CONTENTS ─────────────────────────────────────
    story.append(PageBreak())
    story.append(p("TABLE OF CONTENTS", styles["FrontHeading"]))
    toc = TableOfContents()
    toc.levelStyles = [styles["TOC0"], styles["TOC1"], styles["TOC2"]]
    toc.dotsMinLevel = 0
    story.append(toc)

    # ── PAGE 8: LIST OF FIGURES & LIST OF TABLES ─────────────────────────
    story.append(PageBreak())
    story.append(p("LIST OF FIGURES & LIST OF TABLES", styles["FrontHeading"]))
    story.append(p("List of Figures", styles["Heading2"]))
    fig_list = [
        ["Figure No.", "Figure Description", "Chapter"],
        ["Figure 4.1", "Three-Tier System Architecture & End-to-End HAR Pipeline", "Chapter 4"],
        ["Figure 4.2", "Data Flow Diagrams (Level 0 Context & Level 1 Processes)", "Chapter 4"],
        ["Figure 4.3", "Exact Simple3DCNN Architecture & Tensor Dimensions", "Chapter 4"],
        ["Figure 4.4", "3D Grad-CAM Spatiotemporal Explainability Flowchart", "Chapter 4"],
        ["Figure 5.1", "Video Preprocessing, Uniform Sampling & Normalization Pipeline", "Chapter 5"],
        ["Figure 6.1", "Asynchronous Multithreaded Live Predictor Architecture", "Chapter 6"],
        ["Figure 6.2", "Motion-Energy & Vertical Sobel Calibration Flowchart", "Chapter 6"],
        ["Figure 6.3", "Flask + WebRTC + Render Cloud Deployment Architecture", "Chapter 6"],
        ["Figure 7.1", "Simple3DCNN Layer Parameter Count & Activation Volume Chart", "Chapter 7"],
        ["Figure 7.2", "Verified Grad-CAM Output Visualization (outputs/gradcam_result.png)", "Chapter 7"],
    ]
    story.append(make_table(fig_list, [1.1 * inch, 4.1 * inch, 1.0 * inch], styles))
    story.append(Spacer(1, 14))
    story.append(p("List of Tables", styles["Heading2"]))
    tab_list = [
        ["Table No.", "Table Description", "Chapter"],
        ["Table 2.1", "Comparative Analysis of 15 Surveyed Research Papers", "Chapter 2"],
        ["Table 3.1", "Software Technology Stack & Python Package Specifications", "Chapter 3"],
        ["Table 4.1", "Simple3DCNN Layer-by-Layer Tensor Shapes & Parameter Counts", "Chapter 4"],
        ["Table 5.1", "Curated Dataset Video Properties Inspected via OpenCV", "Chapter 5"],
        ["Table 6.1", "Motion-Energy Calibration Thresholds & Activity Mapping", "Chapter 6"],
        ["Table 6.2", "Flask REST API Endpoints & Payload Specifications", "Chapter 6"],
        ["Table 7.1", "Verified CPU Inference, Grad-CAM & Web Endpoint Measurements", "Chapter 7"],
        ["Table 7.2", "System Functional Integration Test Matrix", "Chapter 7"],
    ]
    story.append(make_table(tab_list, [1.1 * inch, 4.1 * inch, 1.0 * inch], styles))


def build_chapter_1(story, styles):
    story.append(NextPageTemplate("Main"))
    add_chapter_heading(story, "1", "INTRODUCTION", styles)

    story.append(p("1.1 Overview of Human Activity Recognition (HAR)", styles["Heading2"]))
    story.append(p(
        "Human Activity Recognition (HAR) is a sub-discipline of computer vision and pattern "
        "recognition concerned with the automated identification of physical human movements and "
        "actions from sensor streams or digital video sequences. Unlike static image classification, "
        "where semantic category membership can be inferred from a single spatial snapshot (such as "
        "identifying a bicycle or a chair), human actions unfold dynamically over time. An isolated "
        "frame of a person with one foot lifted off the ground could equally belong to walking, "
        "running, kicking, or stumbling; disambiguating the underlying behavior fundamentally requires "
        "observing how body posture evolves across consecutive frames.",
        styles["Body"]
    ))
    story.append(p(
        "Video-based HAR systems encode two complementary modalities of visual information: "
        "<b>spatial semantics</b>—capturing body configuration, limb orientation, clothing, and "
        "contextual objects within each frame—and <b>temporal dynamics</b>—capturing the velocity, "
        "acceleration, periodicity, and trajectory of movement across time. Modern automated video "
        "understanding aims to learn hierarchical representations that fuse both dimensions into "
        "compact, discriminative feature descriptors suitable for classification.",
        styles["Body"]
    ))

    story.append(p("1.2 Evolution from Classical Vision to Deep Spatiotemporal Learning", styles["Heading2"]))
    story.append(p(
        "Historically, early video action recognition pipelines relied heavily on hand-engineered "
        "spatiotemporal descriptors. Techniques such as Space-Time Interest Points (STIP), Histogram "
        "of Oriented Gradients (HOG) [4], Histogram of Optical Flow (HOF), Motion Boundary Histograms "
        "(MBH), and Improved Dense Trajectories (iDT) [12] extracted local motion statistics around "
        "tracked feature points, subsequently encoding them via Bag-of-Visual-Words or Fisher Vectors "
        "prior to Support Vector Machine (SVM) classification. Although accurate on curated laboratory "
        "benchmarks, hand-crafted features suffered from brittle sensitivity to camera shake, "
        "illumination shifts, occlusion, and background clutter.",
        styles["Body"]
    ))
    story.append(p(
        "With the resurgence of deep convolutional networks, researchers initially adapted 2D image "
        "architectures to video via frame-level pooling or Two-Stream CNNs [5], where one network "
        "processed RGB appearance and a second processed pre-computed dense optical flow fields. "
        "While optical flow explicitly represented pixel displacement, computing it via variational "
        "algorithms (e.g., TV-L1) introduced prohibitive latency that prevented real-time deployment. "
        "This bottleneck catalyzed the adoption of Three-Dimensional Convolutional Neural Networks "
        "(3D-CNNs) [2], [3], which extend 2D spatial filters along the temporal axis to learn "
        "spatiotemporal kernels directly from raw RGB frame stacks.",
        styles["Body"]
    ))

    story.append(p("1.3 Motivation: Spatiotemporal Modeling and Explainable AI (XAI)", styles["Heading2"]))
    story.append(p(
        "Despite strong predictive capabilities, deep neural networks operate largely as opaque "
        "black boxes. When a video surveillance or clinical monitoring model flags an unexpected "
        "movement, human operators must understand <i>why</i> that prediction occurred—whether the "
        "network genuinely attended to moving limbs and body kinematics or instead latched onto "
        "spurious background artifacts such as wall textures, lighting flicker, or camera timestamp "
        "overlays. Gradient-weighted Class Activation Mapping (Grad-CAM) [12] addresses this trust "
        "deficit by projecting target class logit gradients back onto the final convolutional feature "
        "maps, generating intuitive spatial attention heatmaps.",
        styles["Body"]
    ))
    story.append(p(
        "A second major motivation driving this project is practical accessibility on standard "
        "commodity hardware. State-of-the-art video backbones like I3D [4], SlowFast [8], TimeSformer "
        "[9], and ViViT [10] typically demand high-memory NVIDIA GPUs for real-time inference. Our "
        "design targets real-time webcam prediction on standard CPU machines (such as an Intel Core i7 "
        "laptop running Windows), combining a compact two-layer 3D-CNN (<code>Simple3DCNN</code>), asynchronous "
        "multithreaded frame acquisition, calibrated idle-posture motion analysis, and an accessible "
        "browser-based web application.",
        styles["Body"]
    ))

    story.append(p("1.4 Problem Statement", styles["Heading2"]))
    story.append(p(
        "Traditional 2D-CNN pipelines fail to capture temporal motion continuity across consecutive "
        "video frames, while heavy multi-stream optical flow and deep 3D/Transformer models cannot "
        "execute smoothly in real time on standard CPU workstations. Furthermore, deep action "
        "classifiers lack transparent visual explanations of their decisions and frequently suffer "
        "from false dynamic predictions (such as classifying a seated user as 'running') due to "
        "minor webcam sensor noise when applied directly to live streams.",
        styles["Body"]
    ))
    story.append(p(
        "Therefore, the core problem addressed in this project is to design, implement, and deploy "
        "an end-to-end <b>Spatiotemporal Explainable Human Activity Recognition System</b> that: "
        "(1) captures joint spatial and temporal features from 16-frame RGB clips using a lightweight "
        "3D-CNN (<code>Simple3DCNN</code>), (2) provides frame-level visual justifications via 3D Grad-CAM "
        "attention heatmaps, (3) prevents static sitting misclassifications via motion-energy "
        "calibration, and (4) exposes real-time webcam and uploaded video inference across desktop, "
        "Streamlit, and Flask WebRTC interfaces.",
        styles["Body"]
    ))

    story.append(p("1.5 Objectives of the Project", styles["Heading2"]))
    objs = [
        "<b>1. Design a Native 3D-CNN Backbone:</b> Implement <code>Simple3DCNN</code> in PyTorch using volumetric <code>nn.Conv3d</code> and <code>nn.MaxPool3d</code> layers operating over standardized <i>(B, 3, 16, 112, 112)</i> video tensors without external optical flow preprocessing.",
        "<b>2. Integrate 3D Grad-CAM Explainability:</b> Hook into the final volumetric convolutional layer (<code>model.conv2</code>) using <code>pytorch_grad_cam</code> to render JET attention heatmaps confirming model focus on active human motion regions.",
        "<b>3. Build a High-Speed Real-Time Predictor:</b> Decouple 30 FPS DirectShow webcam capture from neural forward passes via a multithreaded producer-consumer architecture (<code>live_predictor.py</code>) with an informative HUD.",
        "<b>4. Implement Motion-Energy Idle Calibration:</b> Calculate inter-frame absolute luminance difference (<code>motion_score</code>) and directional Sobel vertical gradients (<code>vert_score</code>) to accurately separate <i>Sitting / Idle</i>, <i>Walking</i>, <i>Running</i>, and <i>Jumping</i>.",
        "<b>5. Deliver Multi-Platform Web Deployment:</b> Create both an interactive Streamlit dashboard (<code>dashboard.py</code>) and a production-ready Flask + WebRTC website (<code>webapp/app.py</code>) ready for Render cloud hosting.",
    ]
    for o in objs:
        story.append(p(f"•  {o}", styles["Bullet"]))

    story.append(p("1.6 Scope and Real-World Applications", styles["Heading2"]))
    apps = [
        "<b>Smart Surveillance & Public Safety:</b> Automated anomaly flagging (sudden running or jumping in restricted corridors) accompanied by Grad-CAM visual localization to assist security operators.",
        "<b>Healthcare & Elderly Assisted Living:</b> Continuous non-intrusive activity monitoring to distinguish restful sitting/idle periods from active walking or sudden vertical falls without wearable sensors.",
        "<b>Sports & Fitness Biomechanics:</b> Real-time posture and motion-intensity feedback for athletic drills, gait assessment, and home workout tracking.",
        "<b>Human-Computer Interaction (HCI):</b> Touchless motion-triggered control interfaces driven directly by standard laptop or browser webcams.",
    ]
    for a in apps:
        story.append(p(f"•  {a}", styles["Bullet"]))

    story.append(p("1.7 Organization of the Report", styles["Heading2"]))
    story.append(p(
        "The remainder of this report is organized as follows. <b>Chapter 2</b> presents a "
        "comprehensive literature survey of 15 influential papers spanning classical action "
        "recognition, 3D-CNNs, Video Transformers, Explainable AI, and benchmark datasets, "
        "culminating in identified research gaps. <b>Chapter 3</b> details functional/non-functional "
        "requirements, hardware/software specifications, and feasibility analysis. <b>Chapter 4</b> "
        "presents the high-level architecture, DFDs, mathematical formulations of 3D convolution and "
        "Grad-CAM, and exact <code>Simple3DCNN</code> layer specifications. <b>Chapter 5</b> explains "
        "data engineering, synthetic/custom datasets, and video preprocessing. <b>Chapter 6</b> walks "
        "through every implemented module—training, offline XAI, live multithreaded predictor, "
        "motion calibration, Streamlit dashboard, and Flask WebRTC site. <b>Chapter 7</b> documents "
        "real verification tests, latency and parameter analysis, Grad-CAM visual evidence, and "
        "limitations. <b>Chapter 8</b> summarizes conclusions and future research directions, followed "
        "by <b>References</b> and <b>Appendix A</b> containing core source code listings.",
        styles["Body"]
    ))


def build_chapter_2(story, styles):
    add_chapter_heading(story, "2", "LITERATURE SURVEY", styles)

    story.append(p("2.1 Overview of Video Action Recognition & Explainability Research", styles["Heading2"]))
    story.append(p(
        "Automated human action recognition has progressed across four distinct technological waves "
        "over the past fifteen years: (1) local hand-crafted spatiotemporal descriptors, (2) two-stream "
        "appearance and optical-flow convolutional networks, (3) volumetric 3D convolutional and "
        "factorized spatiotemporal networks, and (4) self-attention and Vision Transformer video "
        "architectures. Parallel to accuracy breakthroughs, the Explainable AI (XAI) community "
        "pioneered gradient-based and activation-based saliency techniques to interpret deep feature "
        "hierarchies. This chapter examines 15 seminal research works spanning these pillars.",
        styles["Body"]
    ))

    papers = [
        ("2.2.1 Paper 1: Simonyan & Zisserman (2014) — Two-Stream Convolutional Networks",
         "K. Simonyan and A. Zisserman, 'Two-Stream Convolutional Networks for Action Recognition in Videos,' NeurIPS, 2014 [1].",
         "Prior 2D CNN models struggled to capture dynamic motion cues across video clips. The authors proposed decomposing visual processing into two parallel CNN streams: a Spatial Stream accepting single RGB frames to classify scene context and appearance, and a Temporal Stream accepting stacked dense optical flow displacement fields across L consecutive frames. Class scores were fused via late averaging or multi-class linear SVM. While demonstrating that explicit motion representation significantly boosts accuracy on UCF101 and HMDB51, computing dense optical flow externally prior to inference introduces heavy CPU/GPU bottlenecks and prevents unified end-to-end streaming."),
        ("2.2.2 Paper 2: Ji et al. (2013) — Early 3D Convolutional Neural Networks for HAR",
         "S. Ji, W. Xu, M. Yang, and K. Yu, '3D Convolutional Neural Networks for Human Action Recognition,' IEEE TPAMI, 2013 [2].",
         "One of the earliest attempts to generalize 2D convolutions directly into the time domain for video surveillance. The authors constructed a 3D-CNN that applies 3D kernels across contiguous frame windows, extracting multiple information channels (gray, gradients along x and y, optical flow along x and y) from input frames. Feature maps in convolutional layers are connected to multiple contiguous frames in the previous layer, capturing motion natively. Although pioneering, the network depth was constrained by early hardware limits and still relied partly on precomputed gradient/flow channels."),
        ("2.2.3 Paper 3: Tran et al. (2015) — C3D: Learning Spatiotemporal Features with 3D ConvNets",
         "D. Tran, L. Bourdev, R. Fergus, L. Torresani, and M. Paluri, 'Learning Spatiotemporal Features with 3D Convolutional Networks,' IEEE ICCV, 2015 [3].",
         "This landmark paper systematically searched 3D convolutional kernel geometries and established homogeneous 3x3x3 spatiotemporal kernels across all layers (dubbed C3D) as optimal for generic video feature extraction on 16-frame clips at 112x112 resolution—the exact input geometry adopted in our project. C3D operates directly on raw RGB clips without optical flow and scales effectively across action classification, scene recognition, and video similarity tasks. Its primary drawback is an enormous memory and computational footprint (~60–78 million parameters across eight 3D conv layers and large FC layers), making real-time CPU deployment difficult."),
        ("2.2.4 Paper 4: Carreira & Zisserman (2017) — I3D (Inflated 3D ConvNet) & Kinetics",
         "J. Carreira and A. Zisserman, 'Quo Vadis, Action Recognition? A New Model and the Kinetics Dataset,' IEEE CVPR, 2017 [4].",
         "Training deep 3D-CNNs from scratch on small datasets like UCF101 (~13k clips) led to severe overfitting due to high parameter counts. Carreira and Zisserman solved this by 'inflating' 2D Inception-V1 kernels pre-trained on ImageNet: every NxN spatial filter was replicated N times along the temporal axis and rescaled to form NxNxN 3D kernels. Paired with the release of the large-scale Kinetics-400 dataset, Two-Stream I3D established a strong benchmark jump. However, full I3D still pairs RGB and optical flow streams and demands substantial GPU memory."),
        ("2.2.5 Paper 5: Tran et al. (2018) — R(2+1)D Factorized Spatiotemporal Convolutions",
         "D. Tran, H. Wang, L. Torresani, J. Ray, Y. LeCun, and M. Paluri, 'A Closer Look at Spatiotemporal Convolutions for Action Recognition,' IEEE CVPR, 2018 [5].",
         "Full 3D convolutions couple spatial and temporal filtering into a single parameter-heavy operation. Tran et al. investigated factorizing a 3D kernel of size t x d x d into a 2D spatial convolution (1 x d x d) followed immediately by a 1D temporal convolution (t x 1 x 1). This R(2+1)D decomposition doubles the number of non-linear ReLU activations for the same parameter budget, improving optimization ease and outperforming monolithic 3D ResNets on Kinetics and Sports-1M. Despite parameter efficiency, deep residual stacks remain heavy for low-power edge laptops."),
        ("2.2.6 Paper 6: Hara et al. (2018) — 3D ResNet Architectures",
         "K. Hara, H. Kataoka, and Y. Satoh, 'Can Spatiotemporal 3D CNNs Retrace the History of 2D CNNs and ImageNet?,' IEEE CVPR, 2018 [6].",
         "Investigated whether deep residual 3D architectures (3D ResNet-18, ResNet-50, ResNet-101, ResNeXt-101) could match the representational scaling seen in 2D image recognition when trained on Kinetics-400. The study confirmed that shallow 3D-CNNs overfit small datasets, whereas deep 3D ResNets pre-trained on Kinetics transfer effectively to UCF101 and HMDB51. While demonstrating the power of skip connections in 3D space-time, 3D ResNet-50+ models require significant GPU compute for live frame-by-frame inference."),
        ("2.2.7 Paper 7: Wang et al. (2018) — Non-Local Neural Networks",
         "X. Wang, R. Girshick, A. Gupta, and K. He, 'Non-local Neural Networks,' IEEE CVPR, 2018 [7].",
         "Standard 3D convolutions operate over small local neighborhoods (e.g., 3x3x3), requiring deep stacking to model long-range pixel interactions across distant frames or across a wide scene. Inspired by non-local means filtering, Wang et al. inserted Non-Local self-attention blocks that compute pairwise affinity between every spatiotemporal position and every other position in a feature tensor. While boosting accuracy on Kinetics and Charades, quadratic O((THW)^2) matrix multiplication scales poorly in memory and latency."),
        ("2.2.8 Paper 8: Feichtenhofer et al. (2019) — SlowFast Networks for Video Recognition",
         "C. Feichtenhofer, H. Fan, J. Malik, and K. He, 'SlowFast Networks for Video Recognition,' IEEE ICCV, 2019 [8].",
         "Motivated by the biological parvocellular and magnocellular pathways of the primate visual cortex, SlowFast employs two asymmetric pathways: a 'Slow' pathway operating at a low frame rate with high channel capacity to capture spatial semantics (appearance, objects), and a 'Fast' pathway operating at a high frame rate (8x temporal resolution) with lightweight channel capacity (e.g., 1/8 width) to capture rapid motion dynamics. Lateral connections fuse Fast into Slow features. Though highly accurate, maintaining dual-rate synchronized feature pyramids adds architectural complexity."),
        ("2.2.9 Paper 9: Bertasius et al. (2021) — TimeSformer (Space-Time Attention)",
         "G. Bertasius, H. Wang, and L. Torresani, 'Is Space-Time Attention All You Need for Video Understanding?,' ICML, 2021 [9].",
         "Replaced convolutional inductive biases entirely with pure self-attention over space-time video patches. To avoid the intractable cost of joint space-time attention across all tokens, TimeSformer introduced 'Divided Space-Time Attention' (T+S), applying temporal attention across frames at identical spatial patch locations followed by spatial attention within each frame. While achieving competitive accuracy on Kinetics-400 and Something-Something-V2, Vision Transformers require massive pre-training corpora and heavy GPU acceleration."),
        ("2.2.10 Paper 10: Arnab et al. (2021) — ViViT: A Video Vision Transformer",
         "A. Arnab, M. Dehghani, G. Heigold, C. Sun, M. Lucic, and C. Schmid, 'ViViT: A Video Vision Transformer,' IEEE ICCV, 2021 [10].",
         "Extended ViT to video via tubelet embeddings and four factorized transformer variants, demonstrating strong performance on long-horizon video benchmarks. Similar to TimeSformer, ViViT exhibits high parameter counts, large memory footprints for multi-head attention maps, and lacks intrinsic local convolutional inductive bias when trained on small custom datasets."),
        ("2.2.11 Paper 11: Zhou et al. (2016) — Class Activation Mapping (CAM)",
         "B. Zhou, A. Khosla, A. Lapedriza, A. Oliva, and A. Torralba, 'Learning Deep Features for Discriminative Localization,' IEEE CVPR, 2016 [11].",
         "Demonstrated that CNNs trained only with image-level class labels preserve remarkable spatial localization capabilities in their final convolutional feature maps. By replacing fully connected layers with a Global Average Pooling (GAP) layer feeding directly into a linear softmax classifier, CAM projects class weights back onto convolutional maps to highlight discriminative image regions. Its major limitation is architectural rigidity: models containing multi-layer FC heads (such as standard VGG or our Simple3DCNN) must be modified and retrained to use GAP."),
        ("2.2.12 Paper 12: Selvaraju et al. (2017) — Grad-CAM (Gradient-Weighted CAM)",
         "R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, 'Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization,' IEEE ICCV, 2017 [12].",
         "Grad-CAM generalizes CAM to virtually any CNN architecture—including models with dense fully connected layers, RNN decoders, or multimodal heads—without requiring architectural modification or retraining. By computing the gradient of the target class score y^c with respect to the feature map activations A^k of any chosen convolutional layer and global-average-pooling those gradients to obtain importance weights alpha_k^c, Grad-CAM produces coarse localization heatmaps passed through ReLU. This exact mathematical formulation underpins the XAI engine in our project, hooked onto <code>model.conv2</code>."),
        ("2.2.13 Paper 13: Chattopadhay et al. (2018) — Grad-CAM++",
         "A. Chattopadhay, A. Sarkar, P. Howlader, and V. N. Balasubramanian, 'Grad-CAM++: Generalized Gradient-Based Visual Explanations for Deep Convolutional Networks,' IEEE WACV, 2018 [13].",
         "Identified that standard Grad-CAM treats positive and negative spatial gradients equally when taking a simple unweighted spatial average, which can diminish localization coverage when multiple instances of the same object/actor appear in a scene. Grad-CAM++ introduces pixel-wise weighting using second- and third-order partial derivatives of the class logit. While superior for multi-object scenes, higher-order derivative computation increases CPU overhead during real-time streaming."),
        ("2.2.14 Paper 14: Soomro et al. (2012) — UCF101 Action Recognition Dataset",
         "K. Soomro, A. R. Zamir, and M. Shah, 'UCF101: A Dataset of 101 Human Actions Classes From Videos in The Wild,' CRCV Tech. Rep., 2012 [14].",
         "Provided 13,320 real-world user-uploaded videos spanning 101 human action categories across five broad groups (Human-Object Interaction, Body-Motion Only, Human-Human Interaction, Playing Musical Instruments, and Sports). UCF101 standardized camera motion, varied lighting, and cluttered background benchmarks, and directly influenced the modular class-folder directory organization (<code>dataset/&lt;class&gt;/&lt;video&gt;.mp4</code>) used in our preprocessing scripts."),
        ("2.2.15 Paper 15: Stergiou & Poppe (2019) — Survey on Spatiotemporal Deep Learning",
         "A. Stergiou and R. Poppe, 'Analyzing Human-Human Interactions: A Survey on Spatiotemporal Deep Learning Methods,' CVIU, 2019 [15].",
         "Systematically compared 2D, 3D, RNN/LSTM, and graph-based human interaction models, highlighting key gaps in existing literature: computational bottlenecks in live streaming, sensitivity to irrelevant background motion, and an urgent need to pair 3D spatiotemporal representations with visual explainability tools to validate learned body-part focus."),
    ]

    for title, cite, body in papers:
        story.append(p(title, styles["Heading3"]))
        story.append(p(f"<i>Citation: {cite}</i>", styles["Body"]))
        story.append(p(body, styles["Body"]))

    story.append(p("2.3 Comparative Summary of Surveyed Literature", styles["Heading2"]))
    comp_rows = [
        ["#", "Authors (Year)", "Method / Contribution", "Strength", "Limitation / Gap"],
        ["1", "Simonyan & Zisserman (2014)", "Two-Stream CNN", "Explicit flow boosts accuracy", "Heavy optical flow precomputation"],
        ["2", "Ji et al. (2013)", "Early 3D-CNN", "Pioneered 3D video kernels", "Shallow network; auxiliary channels"],
        ["3", "Tran et al. (2015)", "C3D (3x3x3, 16x112x112)", "Raw RGB spatiotemporal features", "Heavy (~60M+ params), GPU-bound"],
        ["4", "Carreira & Zisserman (2017)", "I3D + Kinetics-400", "Inflated ImageNet 2D->3D", "High GPU memory; dual stream"],
        ["5", "Tran et al. (2018)", "R(2+1)D Factorization", "Extra ReLUs; easier optimization", "Deep stacks slow on CPU"],
        ["6", "Hara et al. (2018)", "3D ResNet-18/50/101", "Proved deep 3D scaling", "Overfits small custom datasets"],
        ["7", "Wang et al. (2018)", "Non-Local Networks", "Long-range self-attention", "Quadratic compute complexity"],
        ["8", "Feichtenhofer et al. (2019)", "SlowFast Networks", "Dual frame-rate pathways", "Complex multi-branch tuning"],
        ["9", "Bertasius et al. (2021)", "TimeSformer", "Divided space-time attention", "Requires huge training data"],
        ["10", "Arnab et al. (2021)", "ViViT", "Tubelet video transformer", "Prohibitive for edge CPU"],
        ["11", "Zhou et al. (2016)", "CAM", "Spatial visual localization", "Requires GAP; no FC heads"],
        ["12", "Selvaraju et al. (2017)", "Grad-CAM", "Architecture-agnostic XAI", "Primarily studied on 2D images"],
        ["13", "Chattopadhay et al. (2018)", "Grad-CAM++", "Better multi-instance maps", "Extra derivative overhead"],
        ["14", "Soomro et al. (2012)", "UCF101 Benchmark", "101 realistic action classes", "No built-in static idle class"],
        ["15", "Stergiou & Poppe (2019)", "Spatiotemporal Survey", "Identified XAI + latency gaps", "Survey only; no implementation"],
    ]
    story.append(make_table(
        comp_rows,
        [0.32 * inch, 1.35 * inch, 1.45 * inch, 1.50 * inch, 1.60 * inch],
        styles
    ))
    story.append(p("Table 2.1: Comparative Analysis of 15 Surveyed Research Papers.", styles["Caption"]))

    story.append(p("2.4 Synthesis of Research Gaps & Problem Formulation", styles["Heading2"]))
    gaps = [
        "<b>Gap 1 — Computational Heaviness on Commodity CPUs:</b> Models like C3D, I3D, SlowFast, and ViViT assume multi-GPU servers. Standard university/laptop CPU environments cannot achieve interactive 25–30 FPS webcam prediction with deep 50-layer 3D backbones.",
        "<b>Gap 2 — Lack of Spatiotemporal Explainability:</b> Majority of HAR pipelines optimize only Top-1 classification scores while providing zero visual evidence showing whether predictions stem from moving human limbs or background clutter.",
        "<b>Gap 3 — Static Posture vs. Dynamic Motion Confusion:</b> Real-time webcam streams introduce subtle pixel sensor noise and micro-movements (breathing, typing) while a user sits idle. Without explicit motion-energy calibration, raw classifiers frequently misclassify static sitting as walking or running.",
        "<b>Gap 4 — Fragmented Deployment Interfaces:</b> Research scripts rarely unify offline training, XAI heatmap visualization, low-latency desktop OpenCV capture, and browser-accessible WebRTC interfaces in a single reproducible repository.",
    ]
    for g in gaps:
        story.append(p(f"•  {g}", styles["Bullet"]))


def build_chapter_3(story, styles):
    add_chapter_heading(story, "3", "SYSTEM REQUIREMENTS & FEASIBILITY STUDY", styles)

    story.append(p("3.1 Functional Requirements", styles["Heading2"]))
    story.append(p(
        "Functional requirements specify the exact behavioral capabilities implemented across the "
        "training, offline inference, live desktop, dashboard, and web components of the system:",
        styles["Body"]
    ))
    freqs = [
        "<b>FR1 — Automated Dataset Ingestion & Preprocessing:</b> The system shall scan class-organized subdirectories (<code>dataset/&lt;activity&gt;/</code>) via <code>VideoDataset</code>, extract 16 evenly spaced frames using <code>np.linspace</code>, resize frames to <i>112x112</i> RGB, zero-pad short clips, and normalize pixels to <i>[0.0, 1.0]</i>.",
        "<b>FR2 — 3D-CNN Training & Weight Persistence:</b> <code>train.py</code> shall train <code>Simple3DCNN</code> using Adam and Cross-Entropy loss and persist learned parameters to <code>outputs/model_final.pth</code>.",
        "<b>FR3 — Offline Grad-CAM Visual Explanation:</b> <code>inference_gradcam.py</code> shall run forward/backward passes targeting <code>model.conv2</code> and save side-by-side original frame and JET heatmap comparisons to <code>outputs/gradcam_result.png</code>.",
        "<b>FR4 — High-Speed Desktop Live Prediction:</b> <code>live_predictor.py</code> shall capture webcam video via DirectShow (<code>CAP_DSHOW</code>), buffer 16 frames asynchronously, display real-time activity labels, confidence bar, FPS counter, and toggleable side-by-side / overlay Grad-CAM HUDs.",
        "<b>FR5 — Motion-Energy Idle Calibration:</b> Both live desktop and web engines shall compute inter-frame pixel differences (<code>motion_score</code>) and Sobel vertical gradients (<code>vert_score</code>) to distinguish <i>Sitting / Idle</i>, <i>Walking</i>, <i>Running</i>, and <i>Jumping</i>.",
        "<b>FR6 — Interactive Streamlit Dashboard:</b> <code>dashboard.py</code> shall offer a two-tab interface supporting live webcam streaming and uploaded/sample full-video MP4 processing with downloadable Grad-CAM annotated video.",
        "<b>FR7 — Flask Web Application & REST APIs:</b> <code>webapp/app.py</code> shall capture browser webcam frames via WebRTC <code>getUserMedia</code>, process <code>/api/predict_frame</code> and <code>/api/predict_video</code> requests, and display live predictions alongside a JET motion-energy heatmap.",
    ]
    for fr in freqs:
        story.append(p(f"•  {fr}", styles["Bullet"]))

    story.append(p("3.2 Non-Functional Requirements", styles["Heading2"]))
    nfrs = [
        "<b>NFR1 — Responsiveness & Display Frame Rate:</b> The native desktop predictor shall keep UI rendering decoupled from neural inference so webcam preview stays smooth (~25–30 FPS) even when CPU Grad-CAM evaluation takes ~1.9 seconds per update.",
        "<b>NFR2 — Thread Safety:</b> Shared frame buffers (<code>deque(maxlen=16)</code>), current prediction labels, confidence scores, and heatmaps in <code>FastLivePredictor</code> shall be guarded via <code>threading.Lock()</code>.",
        "<b>NFR3 — CPU Portability:</b> All PyTorch tensors and saved checkpoints shall load safely with <code>map_location='cpu'</code> without requiring CUDA GPUs.",
        "<b>NFR4 — Web Upload Bounds & Resource Hygiene:</b> Flask configuration enforces <code>MAX_CONTENT_LENGTH = 100 MB</code>, validates file extensions (<code>.mp4</code>, <code>.avi</code>, <code>.mov</code>, <code>.mkv</code>), and deletes temporary uploaded files immediately after frame sampling.",
        "<b>NFR5 — Maintainability & Modularity:</b> Model definition (<code>models/cnn3d.py</code>), dataset loading (<code>dataset.py</code>), training (<code>train.py</code>), and deployment interfaces remain strictly decoupled.",
    ]
    for nfr in nfrs:
        story.append(p(f"•  {nfr}", styles["Bullet"]))

    story.append(p("3.3 Hardware Requirements", styles["Heading2"]))
    hw_tbl = [
        ["Component", "Minimum Specification", "Observed Development Environment"],
        ["Processor (CPU)", "Dual-core x86_64 @ 2.0 GHz", "Intel Core i7 (Lenovo ThinkPad, 64-bit)"],
        ["System Memory (RAM)", "8 GB RAM (for 205M FC weights)", "16 GB RAM recommended for PyTorch + OpenCV"],
        ["Storage Space", "2 GB free disk space", "SSD storage (~820 MB checkpoint + video assets)"],
        ["Camera Input", "720p USB or Integrated Webcam", "Integrated 640x480 @ 30 FPS (DirectShow / WebRTC)"],
        ["GPU (Optional)", "Not required (CPU-first design)", "Optional CUDA GPU automatically detected by train.py"],
    ]
    story.append(make_table(hw_tbl, [1.5 * inch, 2.2 * inch, 2.5 * inch], styles))
    story.append(p("Table 3.1a: Hardware Environment Specifications.", styles["Caption"]))

    story.append(p("3.4 Software & Technology Stack", styles["Heading2"]))
    story.append(p(
        "The software stack verified during system execution (via <code>check_env.py</code> and "
        "<code>requirements.txt</code> / <code>webapp/requirements.txt</code>) is summarized below:",
        styles["Body"]
    ))
    sw_tbl = [
        ["Layer / Role", "Technology / Library", "Verified Version / Purpose"],
        ["Operating System", "Microsoft Windows 10/11 (x64)", "Local development; Linux container on Render cloud"],
        ["Programming Language", "Python", "Python 3.11.3 (MSC v.1934 64-bit)"],
        ["Deep Learning Core", "PyTorch & TorchVision", "PyTorch 2.11.0+cpu (Conv3d, MaxPool3d, Adam, CrossEntropy)"],
        ["Computer Vision", "OpenCV (opencv-python / headless)", "OpenCV 4.13.0 (VideoCapture, CAP_DSHOW, Sobel, JET)"],
        ["Explainable AI", "pytorch-grad-cam (grad-cam)", "GradCAM & show_cam_on_image for 3D conv2 heatmaps"],
        ["Numerical & ML Utils", "NumPy, Scikit-learn, Matplotlib", "Tensor shaping, linspace sampling, metrics & plots"],
        ["Interactive Dashboard", "Streamlit & Pillow", "Localhost dashboard (port 8501) with glassmorphic CSS"],
        ["Production Web App", "Flask, Gunicorn, WebRTC", "Web server (port 5000 / $PORT), 2 Gunicorn workers"],
        ["Documentation Tools", "ReportLab & python-pptx", "Automated project PDF report & 17-slide PPTX deck"],
    ]
    story.append(make_table(sw_tbl, [1.5 * inch, 1.9 * inch, 2.8 * inch], styles))
    story.append(p("Table 3.1: Software Technology Stack & Verified Environment Versions.", styles["Caption"]))

    story.append(p("3.5 Feasibility Analysis", styles["Heading2"]))
    story.append(p(
        "<b>Technical Feasibility:</b> Every foundational component—PyTorch 3D convolutions, "
        "gradient-based CAM backpropagation, OpenCV DirectShow capture, and browser WebRTC "
        "<code>getUserMedia</code>—is mature, open-source, and verified in Python 3.11. Decoupling "
        "display and inference threads plus providing a lightweight motion-energy fallback in the "
        "web server guarantees smooth operation even without discrete GPUs.",
        styles["Body"]
    ))
    story.append(p(
        "<b>Operational Feasibility:</b> End users interact through familiar interfaces: either "
        "keyboard toggles (<code>Q</code>, <code>M</code>, <code>H</code>) in a native desktop "
        "window or point-and-click tabs in a browser. No technical expertise is needed to interpret "
        "color-coded confidence bars and intuitive JET attention heatmaps.",
        styles["Body"]
    ))
    story.append(p(
        "<b>Economic Feasibility:</b> The entire software toolchain is 100% open-source under MIT, "
        "BSD, and Apache licenses, requiring zero paid software licenses. Local execution runs on "
        "existing student laptops, while cloud deployment uses Render's free web-service tier.",
        styles["Body"]
    ))


def build_chapter_4(story, styles):
    add_chapter_heading(story, "4", "SYSTEM ARCHITECTURE & DESIGN", styles)

    story.append(p("4.1 High-Level System Architecture", styles["Heading2"]))
    story.append(p(
        "The system follows a clean three-tier modular architecture separating <b>User Interfaces</b>, "
        "<b>Frame Processing & Calibration</b>, and <b>Deep Learning / Explainable AI Core</b>. "
        "Whether frames arrive from a local DirectShow webcam (<code>live_predictor.py</code>), "
        "a Streamlit loop (<code>dashboard.py</code>), a pre-recorded MP4 dataset file, or a remote "
        "browser's WebRTC canvas (<code>webapp/app.py</code>), they converge onto a standardized "
        "16-frame <i>112x112</i> RGB representation before classification and heatmap rendering.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_system_architecture(),
        p("Figure 4.1: Three-Tier System Architecture & End-to-End HAR Pipeline.", styles["Caption"])
    ]))

    story.append(p("4.2 Data Flow Diagrams (DFD Level 0 & Level 1)", styles["Heading2"]))
    story.append(p(
        "At Level 0 (Context Diagram), the HAR & XAI system acts as a single transformation node "
        "ingesting raw video frames from either a webcam or uploaded file and emitting human-readable "
        "activity predictions, confidence scores, and overlaid Grad-CAM attention visualizations. "
        "At Level 1, the internal pipeline decomposes into four cohesive processes: (1.0) Video "
        "Ingestion and 16-Frame Sliding Buffering, (2.0) Spatial Resizing and Motion-Energy Extraction, "
        "(3.0) Spatiotemporal <code>Simple3DCNN</code> Inference and Threshold Calibration, and "
        "(4.0) 3D Grad-CAM Heatmap Computation reading trained parameters from "
        "<code>outputs/model_final.pth</code>.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_dfd(),
        p("Figure 4.2: Data Flow Diagrams (Level 0 Context & Level 1 Processes).", styles["Caption"])
    ]))

    story.append(p("4.3 Simple3DCNN Model Design (models/cnn3d.py)", styles["Heading2"]))
    story.append(p(
        "The core deep learning classifier is defined by the <code>Simple3DCNN</code> class in "
        "<code>models/cnn3d.py</code>. Designed for conceptual clarity, direct 3D Grad-CAM "
        "compatibility, and ease of training on small custom clips, it accepts 5D volumetric tensors "
        "of shape <i>(B, C, T, H, W) = (B, 3, 16, 112, 112)</i>, where <i>B</i> is batch size, "
        "<i>C=3</i> represents RGB channels, <i>T=16</i> represents temporal frame depth, and "
        "<i>112x112</i> represents spatial resolution.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_cnn_architecture(),
        p("Figure 4.3: Exact Simple3DCNN Architecture & Tensor Dimensions.", styles["Caption"])
    ]))

    story.append(p(
        "Notice a deliberate temporal design choice in the first pooling stage: <code>pool1</code> "
        "uses asymmetric kernel size <code>(1, 2, 2)</code> and stride <code>(1, 2, 2)</code>. "
        "This halves spatial height and width from <i>112x112</i> to <i>56x56</i> while preserving "
        "all <b>16 temporal frames</b> intact entering <code>conv2</code>. Consequently, "
        "<code>conv2</code> captures rich higher-level motion patterns across the complete temporal "
        "horizon, making it an ideal high-resolution target layer for 3D Grad-CAM before "
        "<code>pool2</code> (kernel <code>(2, 2, 2)</code>) downsamples time to 8 steps and space "
        "to <i>28x28</i>.",
        styles["Body"]
    ))

    cnn_tbl = [
        ["Layer Name", "PyTorch Definition", "Output Shape", "Exact Parameters"],
        ["Input Tensor", "Standardized RGB clip", "(B, 3, 16, 112, 112)", "0"],
        ["conv1 + ReLU", "Conv3d(3, 64, kernel=3, pad=1)", "(B, 64, 16, 112, 112)", "5,184 w + 64 b = 5,248"],
        ["pool1", "MaxPool3d((1,2,2), stride=(1,2,2))", "(B, 64, 16, 56, 56)", "0"],
        ["conv2 + ReLU*", "Conv3d(64, 128, kernel=3, pad=1)", "(B, 128, 16, 56, 56)", "221,184 w + 128 b = 221,312"],
        ["pool2", "MaxPool3d((2,2,2), stride=(2,2,2))", "(B, 128, 8, 28, 28)", "0"],
        ["flatten", "nn.Flatten()", "(B, 802,816)", "0"],
        ["fc1 + ReLU", "nn.Linear(802816, 256)", "(B, 256)", "205,520,896 w + 256 b = 205,521,152"],
        ["fc2 (Logits)", "nn.Linear(256, num_classes=4)", "(B, 4)", "1,024 w + 4 b = 1,028"],
        ["Total", "Sum of trainable parameters", "4 Activity Logits", "205,748,740 (~205.75M)"],
    ]
    story.append(make_table(cnn_tbl, [1.25 * inch, 2.05 * inch, 1.45 * inch, 1.45 * inch], styles))
    story.append(p("Table 4.1: Simple3DCNN Layer-by-Layer Tensor Shapes & Exact Parameter Counts.", styles["Caption"]))

    story.append(p("4.4 Mathematical Foundations of 3D Convolution & Training", styles["Heading2"]))
    story.append(p(
        "In a 2D CNN, convolutional filters slide exclusively over spatial coordinates <i>(x, y)</i>, "
        "yielding static 2D feature maps. In contrast, 3D convolution applies a volumetric kernel "
        "across space <i>(x, y)</i> and temporal depth <i>t</i> simultaneously. Formally, the "
        "activation value <i>v<sub>ij</sub><sup>txy</sup></i> at temporal position <i>t</i> and "
        "spatial location <i>(x, y)</i> in the <i>j</i>-th feature map of layer <i>i</i> is:",
        styles["Body"]
    ))
    story.append(p(
        "v<sub>ij</sub><sup>txy</sup> = ReLU( b<sub>ij</sub> + "
        "&Sigma;<sub>m</sub> &Sigma;<sub>p=0..P-1</sub> &Sigma;<sub>q=0..Q-1</sub> &Sigma;<sub>r=0..R-1</sub> "
        "w<sub>ijm</sub><sup>pqr</sup> &middot; v<sub>(i-1)m</sub><sup>(t+p)(x+q)(y+r)</sup> )",
        styles["Equation"]
    ))
    story.append(p(
        "Here, <i>(P, Q, R) = (3, 3, 3)</i> denotes the 3D kernel dimensions, <i>m</i> indexes input "
        "feature maps from the preceding layer, <i>w<sub>ijm</sub><sup>pqr</sup></i> denotes learnable "
        "spatiotemporal weights, and <i>b<sub>ij</sub></i> is the channel bias. Because weights "
        "<i>w</i> span three consecutive temporal slices <i>t, t+1, t+2</i>, each filter acts as an "
        "end-to-end learned spatiotemporal motion-edge detector.",
        styles["Body"]
    ))
    story.append(p(
        "During training (<code>train.py</code>), raw logits <i>z = (z<sub>1</sub>, ..., z<sub>C</sub>)</i> "
        "output by <code>fc2</code> are evaluated using multi-class Cross-Entropy Loss combining "
        "LogSoftmax and Negative Log-Likelihood:",
        styles["Body"]
    ))
    story.append(p(
        "L<sub>CE</sub>(z, y) = - log( exp(z<sub>y</sub>) / &Sigma;<sub>c=1..C</sub> exp(z<sub>c</sub>) )",
        styles["Equation"]
    ))
    story.append(p(
        "Parameters are updated via the Adam optimizer (learning rate &eta; = 0.001, default "
        "moment decay factors &beta;<sub>1</sub> = 0.9, &beta;<sub>2</sub> = 0.999), maintaining "
        "exponentially decaying averages of first and second gradient moments per parameter.",
        styles["Body"]
    ))

    story.append(p("4.5 3D Grad-CAM Mathematical Formulation & Target Layer Selection", styles["Heading2"]))
    story.append(p(
        "To generate visual explanations for why <code>Simple3DCNN</code> assigns a video clip to "
        "activity class <i>c</i>, we hook <code>pytorch_grad_cam.GradCAM</code> onto the final "
        "convolutional block <code>target_layers = [model.conv2]</code>, whose activation tensor "
        "<i>A</i> has shape <i>(128, 16, 56, 56)</i>. First, the class-specific logit score "
        "<i>y<sup>c</sup></i> (pre-softmax) is differentiated with respect to every element of "
        "feature map <i>A<sup>k</sup></i>. Global Average Pooling across temporal depth <i>T</i> "
        "and spatial dimensions <i>(H, W)</i> yields neuron importance weights "
        "<i>&alpha;<sub>k</sub><sup>c</sup></i>:",
        styles["Body"]
    ))
    story.append(p(
        "&alpha;<sub>k</sub><sup>c</sup> = (1 / (T &middot; H &middot; W)) "
        "&Sigma;<sub>t</sub> &Sigma;<sub>u</sub> &Sigma;<sub>v</sub> "
        "(&part;y<sup>c</sup> / &part;A<sub>tuv</sub><sup>k</sup>)",
        styles["Equation"]
    ))
    story.append(p(
        "Next, a weighted linear combination of the 128 forward feature maps is passed through ReLU "
        "so that only features exerting a positive influence on class <i>c</i> survive:",
        styles["Body"]
    ))
    story.append(p(
        "L<sub>Grad-CAM</sub><sup>c</sup> = ReLU( &Sigma;<sub>k=1..128</sub> &alpha;<sub>k</sub><sup>c</sup> A<sup>k</sup> )",
        styles["Equation"]
    ))
    story.append(p(
        "The resulting saliency volume of shape <i>(1, 16, 112, 112)</i> is rescaled to the display "
        "resolution <i>(W, H)</i>, intensity-boosted (clipped at 1.5x for clearer visual contrast "
        "in <code>dashboard.py</code> and <code>live_predictor.py</code>), mapped through "
        "OpenCV's <code>COLORMAP_JET</code> spectrum (blue = low attention, red = peak attention), "
        "and alpha-blended onto the RGB video frames via <code>show_cam_on_image</code>.",
        styles["Body"]
    ))
    story.append(KeepTogether([
        diag.draw_gradcam_flowchart(),
        p("Figure 4.4: 3D Grad-CAM Spatiotemporal Explainability Flowchart.", styles["Caption"])
    ]))

    story.append(p("4.6 Multi-Interface Deployment Design", styles["Heading2"]))
    story.append(p(
        "To serve diverse practical workflows, the architecture is realized in three complementary "
        "execution modes sharing common conventions: (a) <code>live_predictor.py</code>—an offline, "
        "zero-browser-overhead OpenCV DirectShow desktop application running dual threads for "
        "smooth 30 FPS rendering; (b) <code>dashboard.py</code>—a Streamlit local server on port "
        "8501 providing both live camera monitoring and full-video batch Grad-CAM export; and "
        "(c) <code>webapp/app.py</code>—a production Flask web server using browser WebRTC camera "
        "capture, JSON REST APIs, and Gunicorn worker orchestration for cloud deployment on Render.",
        styles["Body"]
    ))
