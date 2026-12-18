import subprocess, json, base64, os, sys, time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(SCRIPT_DIR, "Lucky-Sales-Brochure.html")
PDF_FILE = os.path.join(SCRIPT_DIR, "Lucky-Sales-Brochure-2026.pdf")
QR_FILE = os.path.join(SCRIPT_DIR, "Lucky-Sales-Brochure-QR.png")

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

html_uri = "file:///" + HTML_FILE.replace("\\", "/").replace(" ", "%20")

print(f"[1/2] Generating PDF from HTML brochure...")
print(f"      Source: {HTML_FILE}")
print(f"      URL:    {html_uri}")

# Use Edge headless to print to PDF
cmd = [
    EDGE_PATH,
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    "--run-all-compositor-stages-before-draw",
    "--print-to-pdf=" + PDF_FILE,
    "--print-to-pdf-no-header",
    "--no-pdf-header-footer",
    html_uri,
]

try:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    # Give it a moment for file write
    time.sleep(2)
    
    if os.path.exists(PDF_FILE) and os.path.getsize(PDF_FILE) > 1000:
        size_kb = os.path.getsize(PDF_FILE) / 1024
        print(f"      PDF generated successfully! ({size_kb:.0f} KB)")
    else:
        print(f"      Warning: PDF may not have generated correctly.")
        print(f"      stdout: {result.stdout}")
        print(f"      stderr: {result.stderr}")
except Exception as e:
    print(f"      Error generating PDF: {e}")
    print(f"      You can manually print the HTML to PDF:")
    print(f"      1. Open {HTML_FILE} in your browser")
    print(f"      2. Press Ctrl+P and choose 'Save as PDF'")

# Generate QR code
print(f"\n[2/2] Generating QR code...")

import qrcode
from PIL import Image, ImageDraw, ImageFont

# Create QR code pointing to the PDF file path
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=2,
)
qr.add_data(html_uri)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="#1a1a2e", back_color="white").convert("RGBA")
qr_w, qr_h = qr_img.size

# Build a branded card around the QR code
card_w = qr_w + 80
card_h = qr_h + 220
card = Image.new("RGBA", (card_w, card_h), (255, 255, 255, 255))
draw = ImageDraw.Draw(card)

# Dark header bar
header_h = 70
draw.rectangle([0, 0, card_w, header_h], fill="#1a1a2e")

# Header text
try:
    font_title = ImageFont.truetype("segoeuib.ttf", 24)
    font_sub = ImageFont.truetype("segoeui.ttf", 13)
    font_contact = ImageFont.truetype("segoeuib.ttf", 16)
    font_small = ImageFont.truetype("segoeui.ttf", 11)
except:
    try:
        font_title = ImageFont.truetype("arial.ttf", 24)
        font_sub = ImageFont.truetype("arial.ttf", 13)
        font_contact = ImageFont.truetype("arialbd.ttf", 16)
        font_small = ImageFont.truetype("arial.ttf", 11)
    except:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_contact = font_title
        font_small = font_title

# "LUCKY SALES" title centered in header
title_text = "LUCKY SALES"
title_bbox = draw.textbbox((0, 0), title_text, font=font_title)
title_w = title_bbox[2] - title_bbox[0]
draw.text(((card_w - title_w) / 2, 14), title_text, fill="#e8a838", font=font_title)

sub_text = "Product Catalogue 2026"
sub_bbox = draw.textbbox((0, 0), sub_text, font=font_sub)
sub_w = sub_bbox[2] - sub_bbox[0]
draw.text(((card_w - sub_w) / 2, 46), sub_text, fill="#b0b0c8", font=font_sub)

# QR code
qr_x = (card_w - qr_w) // 2
qr_y = header_h + 16
card.paste(qr_img, (qr_x, qr_y))

# "Scan to view brochure" text
scan_text = "Scan to view brochure"
scan_bbox = draw.textbbox((0, 0), scan_text, font=font_sub)
scan_w = scan_bbox[2] - scan_bbox[0]
draw.text(((card_w - scan_w) / 2, qr_y + qr_h + 10), scan_text, fill="#1a1a2e", font=font_sub)

# Accent line
line_y = qr_y + qr_h + 34
draw.rectangle([card_w//2 - 60, line_y, card_w//2 + 60, line_y + 3], fill="#e8a838")

# Contact numbers
contact_y = line_y + 14
c1 = "8808855855  |  7408666688"
c1_bbox = draw.textbbox((0, 0), c1, font=font_contact)
c1_w = c1_bbox[2] - c1_bbox[0]
draw.text(((card_w - c1_w) / 2, contact_y), c1, fill="#1a1a2e", font=font_contact)

# Footer text
footer_text = "Call / WhatsApp for prices & orders"
f_bbox = draw.textbbox((0, 0), footer_text, font=font_small)
f_w = f_bbox[2] - f_bbox[0]
draw.text(((card_w - f_w) / 2, contact_y + 26), footer_text, fill="#888888", font=font_small)

# Bottom accent bar
draw.rectangle([0, card_h - 8, card_w, card_h], fill="#e8a838")

# Save
card_rgb = card.convert("RGB")
card_rgb.save(QR_FILE, "PNG", quality=95)
print(f"      QR code saved: {QR_FILE}")

print(f"\n✅ All done!")
print(f"   PDF:  {PDF_FILE}")
print(f"   QR:   {QR_FILE}")
