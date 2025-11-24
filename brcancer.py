import gradio as gr

CUSTOM_CSS = """
body {
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "SF Pro Text",
                 "Helvetica Neue", Arial, sans-serif;
    background: radial-gradient(circle at top left, #eef2ff, #fdf2f8 40%, #f9fafb 80%);
}

/* Gradio base */
.gradio-container {
    max-width: 1100px !important;
    margin: 0 auto !important;
    padding: 0 !important;
    background: transparent;
}

/* KEYFRAMES */
@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
    100% { transform: translateY(0px); }
}

@keyframes fadeInUp {
    0% { opacity: 0; transform: translateY(24px); }
    100% { opacity: 1; transform: translateY(0); }
}

@keyframes pulse-soft {
    0% { box-shadow: 0 0 0 0 rgba(248, 113, 113, 0.5); }
    70% { box-shadow: 0 0 0 14px rgba(248, 113, 113, 0); }
    100% { box-shadow: 0 0 0 0 rgba(248, 113, 113, 0); }
}

/* Utility */
.hidden {
    display: none !important;
}

/* NAVBAR */
.navbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 18px 16px;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(18px);
    border-radius: 0 0 18px 18px;
    box-shadow: 0 6px 22px rgba(15, 23, 42, 0.08);
    margin-bottom: 24px;
}

.nav-left {
    display: flex;
    align-items: center;
    gap: 8px;
    font-weight: 600;
    font-size: 20px;
    color: #1f2933;
}

.logo-pill {
    width: 28px;
    height: 28px;
    border-radius: 999px;
    background: linear-gradient(135deg, #fb7185, #f97316);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    font-size: 16px;
}

.nav-right {
    display: flex;
    align-items: center;
    gap: 24px;
    font-size: 14px;
    flex-wrap: wrap;
}

.nav-link {
    color: #4b5563;
    text-decoration: none;
    font-weight: 500;
    position: relative;
    background: transparent;
    border: none;
    padding: 0;
}

.nav-link::after {
    content: "";
    position: absolute;
    left: 0;
    bottom: -4px;
    width: 0;
    height: 2px;
    border-radius: 999px;
    background: linear-gradient(90deg, #fb7185, #60a5fa);
    transition: width 0.25s ease;
}

.nav-link:hover {
    color: #111827;
}

.nav-link:hover::after {
    width: 100%;
}

.nav-cta {
    padding: 8px 18px !important;
    background: linear-gradient(135deg, #fecaca, #fbcfe8) !important;
    border-radius: 999px !important;
    border: 1px solid #fda4af !important;
    color: #111827 !important;
    font-weight: 600 !important;
    text-decoration: none !important;
    box-shadow: 0 6px 18px rgba(248, 113, 113, 0.35) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}

.nav-cta:hover {
    transform: translateY(-1px);
    box-shadow: 0 10px 26px rgba(248, 113, 113, 0.4);
}

/* HERO */
.hero {
    display: grid;
    grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr);
    gap: 32px;
    padding: 32px 24px 26px 24px;
    background: linear-gradient(135deg, rgba(238, 242, 255, 0.98), rgba(255, 241, 242, 0.98));
    border-radius: 28px;
    box-shadow: 0 20px 45px rgba(15, 23, 42, 0.15);
    margin-bottom: 32px;
    animation: fadeInUp 0.7s ease-out;
}

.hero-title {
    font-size: 32px;
    line-height: 1.2;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 12px;
}

.hero-sub {
    font-size: 14px;
    color: #4b5563;
    max-width: 420px;
    margin-bottom: 20px;
}

.hero-highlight {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(248, 250, 252, 0.7);
    border: 1px solid rgba(148, 163, 184, 0.4);
    font-size: 11px;
    font-weight: 500;
    color: #6b7280;
    margin-bottom: 10px;
}

.hero-dot {
    width: 6px;
    height: 6px;
    border-radius: 999px;
    background: #f97373;
}

.hero-buttons {
    display: flex;
    gap: 12px;
    margin-bottom: 18px;
    flex-wrap: wrap;
}

.btn-primary {
    padding: 10px 22px;
    border-radius: 999px;
    border: none;
    background: linear-gradient(135deg, #fb7185, #f97316);
    color: #ffffff;
    font-weight: 600;
    font-size: 14px;
    cursor: pointer;
    animation: pulse-soft 2.4s infinite;
    transform-origin: center;
}

.btn-primary:hover {
    transform: translateY(-1px) scale(1.01);
}

.btn-secondary {
    padding: 10px 22px;
    border-radius: 999px;
    border: 1px solid #c7d2fe;
    background: rgba(239, 246, 255, 0.9);
    color: #1e293b;
    font-weight: 600;
    font-size: 14px;
    cursor: pointer;
    transition: background 0.2s ease, transform 0.2s ease;
}

.btn-secondary:hover {
    background: #e0edff;
    transform: translateY(-1px);
}

/* Hero illustration block */
.hero-illustration {
    background: radial-gradient(circle at 10% 10%, #dbeafe, #e0f2fe);
    border-radius: 22px;
    padding: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.monitor {
    width: 100%;
    max-width: 320px;
    background: #020617;
    border-radius: 18px;
    padding: 16px;
    position: relative;
    box-shadow: 0 18px 32px rgba(15, 23, 42, 0.75);
    animation: float 5.5s ease-in-out infinite;
}

.monitor::after {
    content: "";
    position: absolute;
    inset: -1px;
    border-radius: inherit;
    border: 1px solid rgba(148, 163, 184, 0.45);
    pointer-events: none;
}

.monitor-screen {
    display: grid;
    grid-template-columns: 1.1fr 1fr;
    gap: 8px;
}

.mammo-img {
    background: radial-gradient(circle at 30% 20%, #1f2937, #020617 60%);
    border-radius: 12px;
    position: relative;
    overflow: hidden;
}

.mammo-box {
    border: 2px solid #fb7185;
    border-radius: 6px;
    width: 50%;
    height: 50%;
    position: absolute;
    top: 25%;
    left: 25%;
    box-shadow: 0 0 18px rgba(248, 113, 113, 0.7);
}

.mammo-overlay {
    position: absolute;
    bottom: 12%;
    right: 12%;
    width: 32%;
    height: 22%;
    border-radius: 999px;
    background: radial-gradient(circle, rgba(59, 130, 246, 0.7), rgba(15, 23, 42, 0.9));
}

.monitor-metrics {
    background: rgba(15, 23, 42, 0.98);
    border-radius: 10px;
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 7px;
}

.metric-bar {
    height: 6px;
    border-radius: 999px;
    background: linear-gradient(90deg, #93c5fd, #fb7185);
}

.metric-pill {
    height: 16px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.6);
    margin-top: 4px;
}

/* FEATURE CARDS / "CAROUSEL" */
.features-wrapper {
    background: rgba(255,255,255,0.95);
    border-radius: 20px;
    padding: 18px 18px 16px 18px;
    box-shadow: 0 16px 38px rgba(15, 23, 42, 0.12);
    margin-bottom: 28px;
    animation: fadeInUp 0.7s ease-out;
    animation-delay: 0.1s;
    animation-fill-mode: both;
}

.features-row {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
}

.feature-card {
    background: #f9fafb;
    border-radius: 16px;
    padding: 14px 14px 18px 14px;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
    transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}

.feature-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 16px 32px rgba(15, 23, 42, 0.15);
    background: #ffffff;
}

.feature-card:nth-child(1) { animation: fadeInUp 0.6s ease-out; }
.feature-card:nth-child(2) { animation: fadeInUp 0.6s ease-out 0.05s both; }
.feature-card:nth-child(3) { animation: fadeInUp 0.6s ease-out 0.1s both; }

.feature-icon {
    width: 38px;
    height: 38px;
    border-radius: 999px;
    background: #fee2e2;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
}

.feature-title {
    font-size: 14px;
    font-weight: 600;
    color: #111827;
}

.feature-text {
    font-size: 12px;
    color: #6b7280;
}

.carousel-dots {
    display: flex;
    justify-content: center;
    gap: 6px;
    margin-top: 10px;
}

.dot {
    width: 6px;
    height: 6px;
    border-radius: 999px;
    background: #e5e7eb;
}

.dot.active {
    width: 16px;
    background: linear-gradient(90deg, #fb7185, #60a5fa);
}

/* HOW IT WORKS */
#how-it-works-section {
    padding: 4px 8px 40px 8px;
}

.hiw-title {
    font-size: 20px;
    font-weight: 700;
    color: #111827;
    margin-bottom: 18px;
}

.hiw-row {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 12px;
    align-items: center;
}

.hiw-card {
    background: rgba(255,255,255,0.96);
    border-radius: 16px;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    box-shadow: 0 10px 26px rgba(15, 23, 42, 0.08);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.hiw-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 32px rgba(15, 23, 42, 0.12);
}

.hiw-icon {
    width: 34px;
    height: 34px;
    border-radius: 999px;
    background: #e0f2fe;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
}

.hiw-title-text {
    font-size: 14px;
    font-weight: 600;
    color: #111827;
}

.hiw-sub {
    font-size: 12px;
    color: #6b7280;
}

.hiw-arrow {
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    color: #9ca3af;
}

/* RESULT CARD + DOWNLOAD BUTTON */
.result-card {
    background: rgba(255,255,255,0.96);
    border-radius: 16px;
    padding: 16px 18px;
    margin-top: 10px;
    box-shadow: 0 12px 30px rgba(15,23,42,0.08);
}

.download-btn button {
    margin-top: 8px;
    border-radius: 999px !important;
    border: none !important;
    background: linear-gradient(135deg, #60a5fa, #4f46e5) !important;
    color: #f9fafb !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    padding: 8px 18px !important;
    box-shadow: 0 10px 26px rgba(59,130,246,0.45);
}

.download-btn button:hover {
    transform: translateY(-1px);
}

/* Upload area */
#upload-area {
    margin-top: 10px;
}

/* LOGIN PAGE WRAPPER */
.auth-page {
    display: flex;
    justify-content: center;
    padding: 32px 12px 40px 12px;
}

/* Reuse auth modal card style as login card */
.auth-card {
    background: #ffffff;
    border-radius: 18px;
    padding: 20px 22px 20px 22px;
    box-shadow: 0 24px 60px rgba(15,23,42,0.15);
    width: 100%;
    max-width: 420px;
    border: 1px solid #ffe4e6;
}

/* Tabs on login page */
.auth-tabs {
    display: flex;
    gap: 8px;
    margin-bottom: 14px;
}

.auth-tab-btn {
    flex: 1;
    padding: 8px 10px;
    border-radius: 999px;
    border: 1px solid #e5e7eb;
    background: #f9fafb;
    font-size: 13px;
    font-weight: 600;
    color: #6b7280;
    text-align: center;
    cursor: pointer;
}

.auth-tab-btn.active {
    background: linear-gradient(135deg, #fb7185, #f97316);
    border-color: transparent;
    color: #f9fafb;
    box-shadow: 0 10px 24px rgba(248, 113, 113, 0.4);
}

/* --------- RESPONSIVE BREAKPOINTS --------- */

/* Tablets / small laptops */
@media (max-width: 900px) {
    .navbar {
        flex-direction: column;
        align-items: flex-start;
        gap: 10px;
    }
    .nav-right {
        width: 100%;
        justify-content: space-between;
    }
    .hero {
        grid-template-columns: minmax(0, 1fr);
        padding: 24px 18px 20px 18px;
    }
    .hero-title {
        font-size: 26px;
    }
    .hero-sub {
        max-width: 100%;
    }
    .hero-illustration {
        margin-top: 12px;
    }
    .features-row {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .hiw-row {
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }
}

/* Phones */
@media (max-width: 640px) {
    .navbar {
        padding: 14px 12px;
    }
    .nav-left {
        font-size: 18px;
    }
    .nav-right {
        gap: 12px;
        font-size: 13px;
    }
    .hero {
        padding: 20px 14px 18px 14px;
        margin-bottom: 20px;
        gap: 20px;
    }
    .hero-title {
        font-size: 22px;
    }
    .hero-buttons {
        flex-direction: column;
    }
    .btn-primary, .btn-secondary {
        width: 100%;
        text-align: center;
        justify-content: center;
    }
    .features-wrapper {
        padding: 14px;
    }
    .features-row {
        grid-template-columns: minmax(0, 1fr);
    }
    .hiw-row {
        grid-template-columns: minmax(0, 1fr);
    }
}
"""

# ------------ BACKEND LOGIC ------------

def handle_upload(file):
    if file is None:
        return "No file uploaded yet."
    return f"""### 🩺 Demo AI Screening Result

**File:** `{file.name}`  

**Overall Assessment (Demo):** ⚠️ *Suspicious – requires clinical review*  
**AI Confidence (Demo):** **0.87**  

**Findings (Demo Only):**
- Dense tissue highlighted in upper outer quadrant.
- Small region with irregular margins detected.
- No immediate emergency flagged, but follow-up is recommended.

**Recommendation (Demo):**
This is a *simulated* report for project demonstration only.  
Please consult a qualified radiologist for real-world diagnosis and treatment decisions.
"""

def download_report():
    return "🔒 To download the detailed report as a PDF, please **login or create an account** first.\n\nThis keeps sensitive screening results secure and private."

# page switching
def show_home():
    return gr.update(visible=True), gr.update(visible=False)

def show_login():
    return gr.update(visible=False), gr.update(visible=True)

# login/signup tab switching
def switch_auth_tab(tab):
    if tab == "Login":
        return (
            gr.update(elem_classes=["auth-tab-btn active"]),
            gr.update(elem_classes=["auth-tab-btn"]),
            gr.update(visible=True),
            gr.update(visible=False),
        )
    else:
        return (
            gr.update(elem_classes=["auth-tab-btn"]),
            gr.update(elem_classes=["auth-tab-btn active"]),
            gr.update(visible=False),
            gr.update(visible=True),
        )

def fake_login(email, password):
    return "✅ Login successful (demo only – no real account)."

def fake_signup(name, email, password):
    return "🎉 Signup successful (demo only – account not actually stored)."

# ------------ UI ------------

with gr.Blocks(css=CUSTOM_CSS, title="MammoScan AI") as demo:
    # NAVBAR (shared for both pages)
    with gr.Row(elem_classes=["navbar"]):
        gr.HTML(
            """
            <div class="nav-left">
                <div class="logo-pill">🎗️</div>
                <span>MammoScan AI</span>
            </div>
            """
        )
        with gr.Row(elem_classes=["nav-right"]):
            home_btn = gr.Button("Home", elem_classes=["nav-link"])
            about_btn = gr.Button("About", elem_classes=["nav-link"])
            how_btn = gr.Button("How it Works", elem_classes=["nav-link"])
            login_btn = gr.Button("Login / Signup", elem_classes=["nav-cta"])

    # -------- HOME PAGE --------
    with gr.Column(visible=True) as home_page:
        # HERO
        gr.HTML(
            """
            <section class="hero" id="about">
                <div>
                    <div class="hero-highlight">
                        <span class="hero-dot"></span>
                        AI assistive tool • For educational / research use only
                    </div>
                    <h1 class="hero-title">
                        Early Breast Cancer Detection Using AI &amp; Image Processing
                    </h1>
                    <p class="hero-sub">
                        Experience the power of artificial intelligence for quick and
                        reliable mammogram analysis, designed to support radiologists
                        with clear, visual explanations.
                    </p>
                    <div class="hero-buttons">
                        <button class="btn-primary" onclick="document.getElementById('file-input').click()">
                            Upload Mammogram
                        </button>
                        <button class="btn-secondary">
                            Try Demo
                        </button>
                    </div>
                    <div id="upload-area">
                        <!-- Gradio file input & results live here -->
                    </div>
                </div>
                <div class="hero-illustration">
                    <div class="monitor">
                        <div class="monitor-screen">
                            <div class="mammo-img">
                                <div class="mammo-box"></div>
                                <div class="mammo-overlay"></div>
                            </div>
                            <div class="monitor-metrics">
                                <div class="metric-bar"></div>
                                <div class="metric-bar" style="width: 70%;"></div>
                                <div class="metric-pill"></div>
                                <div class="metric-pill" style="width: 60%;"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>
            """
        )

        # FILE UPLOAD + RESULT + DOWNLOAD
        with gr.Row():
            with gr.Column(scale=1):
                file_input = gr.File(
                    label="Upload Mammogram (Demo)",
                    visible=True,
                    elem_id="file-input",
                )
                with gr.Group(elem_id="result-wrapper"):
                    upload_result = gr.Markdown(
                        "No file uploaded yet.",
                        visible=True,
                        elem_classes=["result-card"],
                    )
                    download_btn = gr.Button(
                        "Download Report (PDF)", elem_classes=["download-btn"]
                    )
                    download_msg = gr.Markdown(visible=True)

        file_input.change(handle_upload, inputs=file_input, outputs=upload_result)
        download_btn.click(download_report, outputs=download_msg)

        # FEATURE CARDS
        gr.HTML(
            """
            <section class="features-wrapper">
                <div class="features-row">
                    <article class="feature-card">
                        <div class="feature-icon">⚡</div>
                        <div class="feature-title">Fast &amp; Accurate AI Screening</div>
                        <div class="feature-text">
                            Deep-learning models highlight suspicious regions in seconds,
                            letting clinicians focus on what matters.
                        </div>
                    </article>
                    <article class="feature-card">
                        <div class="feature-icon" style="background:#e0f2fe;">🔒</div>
                        <div class="feature-title">Secure &amp; Private Analysis</div>
                        <div class="feature-text">
                            Data is encrypted and processed in a controlled environment to
                            protect patient privacy.
                        </div>
                    </article>
                    <article class="feature-card">
                        <div class="feature-icon" style="background:#fee2ff;">📊</div>
                        <div class="feature-title">Visual Explanations for Doctors</div>
                        <div class="feature-text">
                            Heatmaps, bounding boxes and confidence scores make each
                            prediction transparent and easy to review.
                        </div>
                    </article>
                </div>
                <div class="carousel-dots">
                    <span class="dot active"></span>
                    <span class="dot"></span>
                    <span class="dot"></span>
                </div>
            </section>
            """
        )

        # HOW IT WORKS
        gr.HTML(
            """
            <section id="how-it-works-section">
                <h2 class="hiw-title">How it Works</h2>
                <div class="hiw-row">
                    <article class="hiw-card">
                        <div class="hiw-icon">⬆️</div>
                        <div class="hiw-title-text">Upload Image</div>
                        <div class="hiw-sub">
                            Upload a mammogram directly from your workstation or
                            hospital PACS in a secure way.
                        </div>
                    </article>
                    <div class="hiw-arrow">➜</div>
                    <article class="hiw-card">
                        <div class="hiw-icon" style="background:#fee2e2;">🤖</div>
                        <div class="hiw-title-text">AI Analysis</div>
                        <div class="hiw-sub">
                            Our AI engine scans the image, detects anomalies and
                            estimates malignancy risk.
                        </div>
                    </article>
                    <div class="hiw-arrow">➜</div>
                    <article class="hiw-card">
                        <div class="hiw-icon" style="background:#e0e7ff;">📄</div>
                        <div class="hiw-title-text">Report &amp; Guidance</div>
                        <div class="hiw-sub">
                            Receive a concise report with highlighted regions and
                            confidence scores for clinical review.
                        </div>
                    </article>
                </div>
            </section>
            """
        )

    # -------- LOGIN / SIGNUP PAGE --------
    with gr.Column(visible=False) as auth_page:
        with gr.Column(elem_classes=["auth-page"]):
            with gr.Group(elem_classes=["auth-card"]):
                gr.Markdown(
                    "### Welcome to MammoScan AI\nLogin or create your account to securely access reports.",
                )

                # Tabs (we fake them using two buttons + state)
                with gr.Row(elem_classes=["auth-tabs"]):
                    login_tab_btn = gr.Button("Login", elem_classes=["auth-tab-btn active"])
                    signup_tab_btn = gr.Button("Signup", elem_classes=["auth-tab-btn"])

                # Login form
                with gr.Group(visible=True) as login_form:
                    login_email = gr.Textbox(label="Email")
                    login_pass = gr.Textbox(label="Password", type="password")
                    login_submit = gr.Button("Login", variant="primary")
                    login_status = gr.Markdown("")

                # Signup form
                with gr.Group(visible=False) as signup_form:
                    signup_name = gr.Textbox(label="Full Name")
                    signup_email = gr.Textbox(label="Email")
                    signup_pass = gr.Textbox(label="Password", type="password")
                    signup_submit = gr.Button("Create Account", variant="primary")
                    signup_status = gr.Markdown("")

    # -------- EVENTS --------

    # page navigation
    home_btn.click(show_home, outputs=[home_page, auth_page])
    login_btn.click(show_login, outputs=[home_page, auth_page])

    # auth tab switching
    login_tab_btn.click(
        lambda: switch_auth_tab("Login"),
        outputs=[login_tab_btn, signup_tab_btn, login_form, signup_form],
    )
    signup_tab_btn.click(
        lambda: switch_auth_tab("Signup"),
        outputs=[login_tab_btn, signup_tab_btn, login_form, signup_form],
    )

    # fake auth actions
    login_submit.click(fake_login, inputs=[login_email, login_pass], outputs=login_status)
    signup_submit.click(
        fake_signup, inputs=[signup_name, signup_email, signup_pass], outputs=signup_status
    )

demo.launch(share=True)
