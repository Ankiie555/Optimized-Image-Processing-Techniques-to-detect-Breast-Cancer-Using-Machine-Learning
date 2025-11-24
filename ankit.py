"""
MammoScan AI — Gradio demo app (frontend + simulated backend)
Design goals: professional, clean, reassuring.
Color palette and sections per user's spec.
"""

import gradio as gr
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import io
import random
import time

# ------------------------
# Config (colors, text)
# ------------------------
PALETTE = {
    "primary": "#4a6fa5",     # soft blue
    "secondary": "#e91e63",   # pink (breast cancer)
    "accent_green": "#28a745",
    "accent_red": "#dc3545",
    "accent_yellow": "#ffc107",
    "neutral_light": "#f8f9fa",
    "neutral_dark": "#343a40"
}

BRAND_NAME = "MammoScan AI"
HERO_TITLE = "Early Detection Saves Lives"
HERO_SUB = "AI-powered breast cancer detection with 98% accuracy"
DISCLAIMER = (
    "Disclaimer: This tool is for assistance only and does not replace professional medical advice. "
    "Always consult a healthcare professional for diagnosis and treatment."
)

# ------------------------
# Helpers
# ------------------------
def overlay_alerts_on_image(pil_img, boxes, scores, threshold=0.5):
    """
    Draw semi-transparent colored highlights on the image for detected regions.
    boxes: list of (x1,y1,x2,y2) in pixels
    scores: list of floats (0-1)
    """
    base = pil_img.convert("RGBA")
    overlay = Image.new("RGBA", base.size, (255,255,255,0))
    draw = ImageDraw.Draw(overlay)
    for (x1,y1,x2,y2), score in zip(boxes, scores):
        color = PALETTE["accent_red"] if score >= 0.5 else PALETTE["accent_yellow"]
        # convert hex to rgba
        r,g,b = tuple(int(color.lstrip("#")[i:i+2],16) for i in (0,2,4))
        alpha = int(120 + score*100)  # stronger score -> more opaque
        draw.rectangle([x1,y1,x2,y2], fill=(r,g,b,alpha), outline=(255,255,255,200), width=2)
        # score label
        label = f"{int(score*100)}%"
        font = None
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
        except Exception:
            font = ImageFont.load_default()
        text_w, text_h = draw.textsize(label, font=font)
        draw.rectangle([x1, y1-text_h-6, x1+text_w+8, y1], fill=(0,0,0,160))
        draw.text((x1+4, y1-text_h-4), label, fill=(255,255,255,255), font=font)
    combined = Image.alpha_composite(base, overlay).convert("RGB")
    return combined

def simulate_ai_detection(pil_img):
    """
    Simulate analysis. Returns:
    - annotated image (PIL)
    - probability_of_malignancy (float 0..1)
    - recommendation string
    - severity (one of 'low','medium','high')
    """
    w, h = pil_img.size
    # random probability
    prob = round(random.uniform(0.02, 0.97), 3)
    # create random boxes — in a real model these come from detection
    boxes = []
    scores = []
    n = 0
    if prob > 0.6:
        n = random.randint(1, 3)
    elif prob > 0.35:
        n = random.randint(0, 2)
    else:
        n = 0

    for _ in range(n):
        bw = random.randint(int(w*0.08), int(w*0.25))
        bh = random.randint(int(h*0.08), int(h*0.25))
        x1 = random.randint(0, max(0, w - bw - 1))
        y1 = random.randint(0, max(0, h - bh - 1))
        boxes.append((x1, y1, x1 + bw, y1 + bh))
        scores.append(round(random.uniform(max(0.3, prob-0.2), min(0.99, prob+0.2)), 2))

    annotated = overlay_alerts_on_image(pil_img, boxes, scores)
    if prob >= 0.7:
        rec = "High probability detected. Please consult a healthcare professional urgently."
        severity = "high"
    elif prob >= 0.4:
        rec = "Some areas of concern were found. We recommend follow-up with a radiologist."
        severity = "medium"
    else:
        rec = "No significant findings detected. Continue routine screening as advised."
        severity = "low"
    return annotated, prob, rec, severity

# ------------------------
# Gradio action handlers
# ------------------------
def analyze_image(image: Image.Image):
    """
    Receives a PIL image from Gradio Upload component.
    Returns:
      original (PIL), annotated (PIL), probability (float), recommendation (str), badge_color (hex)
    """
    # small delay to feel like 'processing' in demo
    time.sleep(0.9)
    # Ensure we have an RGB image (DICOM handling not included in demo)
    pil_img = image.convert("RGB")
    annotated, prob, rec, severity = simulate_ai_detection(pil_img)
    # decide badge color
    badge = PALETTE["accent_green"] if prob < 0.4 else (PALETTE["accent_yellow"] if prob < 0.7 else PALETTE["accent_red"])
    return pil_img, annotated, float(prob), rec, badge

def handle_auth(mode, username, password):
    """
    Simple demo auth handler for Login / Signup.
    No real database – for presentation only.
    """
    if not username or not password:
        return "⚠️ Please enter both username and password."

    if mode == "Login":
        # Here you would normally check credentials from DB/file
        return f"✅ Logged in as **{username}** (demo only, no real authentication)."
    else:
        # Here you would normally create the account in DB/file
        return f"🎉 Signup successful for **{username}** (demo only, no real account created)."

# ------------------------
# Build Gradio UI
# ------------------------
css = f"""
:root{{
  --primary: {PALETTE['primary']};
  --secondary: {PALETTE['secondary']};
  --green: {PALETTE['accent_green']};
  --red: {PALETTE['accent_red']};
  --yellow: {PALETTE['accent_yellow']};
  --light: {PALETTE['neutral_light']};
  --dark: {PALETTE['neutral_dark']};
}}
body {{ background: var(--light); color: var(--dark); font-family: "Segoe UI", Arial, sans-serif; }}
.header {{
  display:flex; align-items:center; justify-content:space-between;
  padding:18px 28px; background:transparent;
}}
.brand {{
  display:flex; align-items:center; gap:12px;
}}
.brand .logo {{
  width:48px; height:48px; border-radius:10px;
  background:linear-gradient(135deg, rgba(74,111,165,0.12), rgba(233,30,99,0.06));
  display:flex; align-items:center; justify-content:center; font-weight:700; color:var(--primary);
  border: 2px solid rgba(74,111,165,0.12);
}}
.nav a {{ margin-left:16px; color:var(--dark); text-decoration:none; font-weight:600; }}
.hero {{
  display:flex; gap:36px; align-items:center; padding:40px 28px; flex-wrap:wrap;
}}
.hero .left {{
  flex:1 1 420px; max-width:720px;
}}
.hero h1 {{ font-size:40px; margin:0 0 8px 0; color:var(--primary); font-weight:700; }}
.hero p.lead {{ margin:0 0 18px 0; font-size:18px; color:#34495e; }}
.cta {{
  padding:12px 18px; background:var(--primary); color:white; border-radius:10px; font-weight:700;
  text-decoration:none; display:inline-block;
}}
.steps {{
  background:white; border-radius:12px; padding:18px; display:flex; gap:16px; margin-top:18px; box-shadow: 0 6px 18px rgba(40,40,40,0.04);
}}
.step {{ flex:1; text-align:center; padding:8px; }}
.step .icon {{ font-size:28px; margin-bottom:8px; color:var(--primary); }}
.features {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin:28px 0; }}
.feature-card {{ background:white; border-radius:12px; padding:18px; box-shadow: 0 6px 18px rgba(40,40,40,0.03); }}
.footer {{ padding:18px 28px; font-size:13px; color:#6c757d; margin-top:20px; }}
.upload-box {{ border:2px dashed rgba(74,111,165,0.14); background: white; border-radius:12px; padding:22px; text-align:center; }}
.results-summary {{ background:white; padding:12px; border-radius:10px; box-shadow:0 6px 12px rgba(0,0,0,0.03); }}
.disclaimer {{ font-size:12px; color:#6c757d; margin-top:8px; }}
@media (max-width:700px) {{
  .hero h1 {{ font-size:28px; }}
}}
"""

with gr.Blocks(css=css, title=BRAND_NAME) as demo:
    # Header
    with gr.Row(elem_classes="header"):
        with gr.Column(scale=1):
            with gr.Row(elem_classes="brand"):
                gr.Markdown(
                    f"""<div class="logo">💠</div>
                    <div style="font-size:18px;font-weight:700;color:var(--primary)">
                    {BRAND_NAME}
                    </div>"""
                )   
        with gr.Column(scale=2, elem_classes="nav", min_width=200):
            gr.HTML('''
            <div style="text-align:right;">
              <a href="#">Home</a>
              <a href="#howitworks">  How It Works</a>
              <a href="#about">  About</a>
              <a href="#contact">  Contact</a>
              <a href="#login-section" style="margin-left:16px;padding:6px 10px;border:1px solid var(--primary);border-radius:8px;">
                Login / Signup
              </a>
            </div>
            ''')

    # Hero
    with gr.Row(elem_classes="hero"):
        with gr.Column(scale=1, elem_classes="left"):
            gr.Markdown(f"<h1>{HERO_TITLE}</h1>")
            gr.Markdown(f"<p class='lead'>{HERO_SUB}</p>")
            upload_btn = gr.UploadButton("Upload Image", file_types=["image"], elem_id="upload-btn", variant="primary")
            cta = gr.Button("Get Started", elem_id="get-started", variant="primary")
            gr.HTML("<div class='disclaimer' style='margin-top:8px'>{}</div>".format(DISCLAIMER))
            # Steps block
            gr.HTML("""
            <div class="steps" id="howitworks">
              <div class="step"><div class="icon">☁️</div><strong>Upload</strong><div style="font-size:13px;color:#6c757d">Upload your mammogram image</div></div>
              <div class="step"><div class="icon">🧠</div><strong>Analyze</strong><div style="font-size:13px;color:#6c757d">Our AI analyzes the image</div></div>
              <div class="step"><div class="icon">📄</div><strong>Results</strong><div style="font-size:13px;color:#6c757d">Get detailed results in minutes</div></div>
            </div>
            """)

        with gr.Column(scale=1):
            # visual placeholder (doctor/patient image or neutral)
            hero_img = Image.new("RGB", (800, 520), color="#ffffff")
            draw = ImageDraw.Draw(hero_img)
            draw.rectangle([0,0,800,520], fill="#ffffff")
            # Use a soft rounded card to indicate image
            hero_img = hero_img.filter(ImageFilter.GaussianBlur(radius=0.5))
            gr.Image(value=hero_img, show_label=False)

    # Features
    gr.Markdown("### Features")
    with gr.Row(elem_classes="features"):
        for title in ["High Accuracy", "Fast Results", "Secure & Private", "Free to Use"]:
            with gr.Column():
                gr.HTML(
                    f"""<div class="feature-card">
                    <h4 style="margin:0 0 8px 0;color:var(--primary)">{title}</h4>
                    <div style="color:#6c757d;font-size:14px">Professional, reliable service</div>
                    </div>"""
                )

    # Upload & Results area
    gr.Markdown("### Upload & Results")
    with gr.Row():
        with gr.Column(scale=1):
            upload = gr.File(
                label="Drag your mammogram image here or click to browse",
                file_types=[".png",".jpg",".jpeg"],
                file_count="single",
                elem_classes="upload-box"
            )
            # note: DICOM support requires separate handling; mention in UI
            gr.Markdown("<div style='font-size:13px;color:#6c757d;margin-top:6px'>Supported: JPG, PNG (DICOM support requires server-side conversion)</div>")
            analyze_btn = gr.Button("Analyze", variant="primary", elem_id="analyze-btn")
        with gr.Column(scale=1):
            original_img = gr.Image(label="Original Image", interactive=False)
        annotated_img = gr.Image(label="Analysis Overlay", interactive=False)

    # Results summary and recommendations
    with gr.Row():
        with gr.Column(scale=1):
            prob_text = gr.Number(label="Probability of Malignancy (%)", interactive=False)
            prog = gr.Progress()
        with gr.Column(scale=1):
            rec_text = gr.Markdown(label="Recommendations")
            severity_badge = gr.Markdown()

    # ----------------------
    # Login / Signup section
    # ----------------------
    gr.Markdown("### Login / Signup", elem_id="login-section")
    with gr.Row():
        with gr.Column(scale=1):
            mode = gr.Radio(
                ["Login", "Signup"],
                value="Login",
                label="Choose mode"
            )
            username = gr.Textbox(label="Email / Username")
            password = gr.Textbox(label="Password", type="password")
            auth_btn = gr.Button("Continue", variant="primary")
        with gr.Column(scale=1):
            auth_msg = gr.Markdown("")

    auth_btn.click(
        handle_auth,
        inputs=[mode, username, password],
        outputs=[auth_msg]
    )

    # Footer
    gr.HTML(
        f"<div class='footer'>© {BRAND_NAME} — Contact: contact@example.com — Follow us on social media<br><small>{DISCLAIMER}</small></div>"
    )

    # ----------------------
    # Wiring logic
    # ----------------------
    def on_upload_to_image(file_obj):
        """
        Convert uploaded File to PIL Image (Gradio file input returns a temporary path-like file)
        Returns PIL image (for preview) — Gradio's Image component will accept bytes/file-like
        """
        if file_obj is None:
            return None
        # file_obj is a temp file path or dict depending on Gradio version
        if isinstance(file_obj, dict) and "name" in file_obj:
            path = file_obj["name"]
        else:
            path = file_obj
        try:
            img = Image.open(path).convert("RGB")
            # resize for preview (not the source)
            img.thumbnail((1200, 1200))
            bio = io.BytesIO()
            img.save(bio, format="JPEG")
            bio.seek(0)
            return bio
        except Exception as e:
            print("Error opening uploaded image:", e)
            return None

    # When upload finishes, show the uploaded image in the original_img preview
    upload.change(on_upload_to_image, inputs=[upload], outputs=[original_img])

    # Analyze button triggers analysis; note: Gradio may provide the file path directly from upload.
    def analyze_from_file(file_obj):
        if file_obj is None:
            return None, None, None, "No file uploaded", f"<div style='color:{PALETTE['accent_yellow']}'>No data</div>"
        # convert uploaded file to PIL
        if isinstance(file_obj, dict) and "name" in file_obj:
            path = file_obj["name"]
        else:
            path = file_obj
        try:
            pil = Image.open(path).convert("RGB")
        except Exception as e:
            return None, None, None, f"Error opening file: {e}", f"<div style='color:{PALETTE['accent_yellow']}'>Error</div>"

        annotated, prob, rec, badge = analyze_image(pil)
        # format outputs:
        prob_percent = round(prob * 100, 1)
        # Progress bar via gr.Progress is updated inline during long-running tasks; but here we just return value
        badge_html = f"<div style='padding:6px 10px;border-radius:10px;background:{badge};color:#fff;font-weight:700;display:inline-block'>{prob_percent}%</div>"
        return pil, annotated, prob_percent, rec, badge_html

    analyze_btn.click(
        analyze_from_file,
        inputs=[upload],
        outputs=[original_img, annotated_img, prob_text, rec_text, severity_badge]
    )

# ------------------------
# Run
# ------------------------
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False)
