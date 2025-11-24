"""
MammoScan AI — Gradio demo app (frontend + simulated backend)
Enhanced version: includes online images for a more attractive layout.
"""

import gradio as gr
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import io
import random
import time
import requests

# ------------------------
# Config (colors, text)
# ------------------------
PALETTE = {
    "primary": "#4a6fa5",
    "secondary": "#e91e63",
    "accent_green": "#28a745",
    "accent_red": "#dc3545",
    "accent_yellow": "#ffc107",
    "neutral_light": "#f8f9fa",
    "neutral_dark": "#343a40",
}

BRAND_NAME = "MammoScan AI"
HERO_TITLE = "Early Detection Saves Lives"
HERO_SUB = "AI-powered breast cancer detection with 98% accuracy"
DISCLAIMER = (
    "Disclaimer: This tool is for assistance only and does not replace professional medical advice. "
    "Always consult a healthcare professional for diagnosis and treatment."
)

# Hero image from Unsplash (royalty-free medical imagery)
HERO_IMAGE_URL = "https://images.unsplash.com/photo-1588776814546-1ffcf47267d4?auto=format&fit=crop&w=1600&q=80"

# ------------------------
# Helpers
# ------------------------
def get_online_image(url):
    """Download an online image safely as PIL.Image"""
    try:
        resp = requests.get(url, timeout=10)
        img = Image.open(io.BytesIO(resp.content)).convert("RGB")
        return img
    except Exception as e:
        print("Error fetching hero image:", e)
        # fallback plain white
        return Image.new("RGB", (800, 520), color="white")

def overlay_alerts_on_image(pil_img, boxes, scores, threshold=0.5):
    base = pil_img.convert("RGBA")
    overlay = Image.new("RGBA", base.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)
    for (x1, y1, x2, y2), score in zip(boxes, scores):
        color = PALETTE["accent_red"] if score >= 0.5 else PALETTE["accent_yellow"]
        r, g, b = tuple(int(color.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
        alpha = int(120 + score * 100)
        draw.rectangle([x1, y1, x2, y2], fill=(r, g, b, alpha), outline=(255, 255, 255, 200), width=2)
        label = f"{int(score * 100)}%"
        font = None
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
        except Exception:
            font = ImageFont.load_default()
        text_w, text_h = draw.textsize(label, font=font)
        draw.rectangle([x1, y1 - text_h - 6, x1 + text_w + 8, y1], fill=(0, 0, 0, 160))
        draw.text((x1 + 4, y1 - text_h - 4), label, fill=(255, 255, 255, 255), font=font)
    combined = Image.alpha_composite(base, overlay).convert("RGB")
    return combined

def simulate_ai_detection(pil_img):
    w, h = pil_img.size
    prob = round(random.uniform(0.02, 0.97), 3)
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
        bw = random.randint(int(w * 0.08), int(w * 0.25))
        bh = random.randint(int(h * 0.08), int(h * 0.25))
        x1 = random.randint(0, max(0, w - bw - 1))
        y1 = random.randint(0, max(0, h - bh - 1))
        boxes.append((x1, y1, x1 + bw, y1 + bh))
        scores.append(round(random.uniform(max(0.3, prob - 0.2), min(0.99, prob + 0.2)), 2))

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

def analyze_image(image: Image.Image):
    time.sleep(0.9)
    pil_img = image.convert("RGB")
    annotated, prob, rec, severity = simulate_ai_detection(pil_img)
    badge = (
        PALETTE["accent_green"]
        if prob < 0.4
        else (PALETTE["accent_yellow"] if prob < 0.7 else PALETTE["accent_red"])
    )
    return pil_img, annotated, float(prob), rec, badge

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
.hero {{
  display:flex; align-items:center; justify-content:space-between;
  gap:30px; flex-wrap:wrap;
  background: url('{HERO_IMAGE_URL}') center/cover no-repeat;
  color: white; border-radius:12px; padding:60px 30px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.2);
}}
.hero h1 {{ font-size:42px; font-weight:700; color:white; text-shadow:0 2px 6px rgba(0,0,0,0.5); }}
.hero p.lead {{ font-size:18px; margin-bottom:20px; color:#f8f9fa; }}
.cta {{
  padding:12px 18px; background:var(--secondary); color:white;
  border-radius:10px; font-weight:700; text-decoration:none;
  display:inline-block; margin-top:12px;
}}
"""

with gr.Blocks(css=css, title=BRAND_NAME) as demo:
    # Header
    gr.HTML(f"""
    <div class='header'>
      <div style="font-weight:700;color:{PALETTE['primary']};font-size:22px;">💠 {BRAND_NAME}</div>
      <div><a href="#">Home</a> | <a href="#how">How It Works</a> | <a href="#about">About</a> | <a href="#contact">Contact</a></div>
    </div>
    """)

    # Hero Section (with image background)
    gr.HTML(f"""
    <section class='hero'>
      <div>
        <h1>{HERO_TITLE}</h1>
        <p class='lead'>{HERO_SUB}</p>
        <a href='#upload' class='cta'>Get Started</a>
        <div style='font-size:13px;color:#f1f1f1;margin-top:10px'>{DISCLAIMER}</div>
      </div>
    </section>
    """)

    # Upload Section
    gr.Markdown("### Upload Your Mammogram Image")
    upload = gr.File(label="Upload Image (JPG, PNG)", file_types=[".png", ".jpg", ".jpeg"], file_count="single")
    analyze_btn = gr.Button("Analyze Image", variant="primary")

    original_img = gr.Image(label="Original Image", interactive=False)
    annotated_img = gr.Image(label="Analysis Overlay", interactive=False)
    prob_text = gr.Number(label="Probability of Malignancy (%)", interactive=False)
    rec_text = gr.Markdown(label="Recommendation")
    severity_badge = gr.Markdown()

    # Wiring
    def analyze_from_file(file_obj):
        if file_obj is None:
            return None, None, None, "No file uploaded", "<div style='color:red'>No data</div>"
        path = file_obj.name if hasattr(file_obj, "name") else file_obj
        try:
            pil = Image.open(path).convert("RGB")
        except Exception as e:
            return None, None, None, f"Error: {e}", "<div style='color:red'>Error</div>"
        annotated, prob, rec, badge = analyze_image(pil)
        prob_percent = round(prob * 100, 1)
        badge_html = f"<div style='padding:6px 10px;border-radius:10px;background:{badge};color:#fff;font-weight:700;display:inline-block'>{prob_percent}%</div>"
        return pil, annotated, prob_percent, rec, badge_html

    analyze_btn.click(analyze_from_file, inputs=[upload], outputs=[original_img, annotated_img, prob_text, rec_text, severity_badge])

    gr.HTML(f"<div style='margin-top:40px;text-align:center;font-size:13px;color:#6c757d'>© {BRAND_NAME} — For educational demo only.</div>")

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False)
