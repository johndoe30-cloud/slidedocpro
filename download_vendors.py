import urllib.request
from pathlib import Path

VENDOR_DIR = Path("src/assets/vendor")
VENDOR_DIR.mkdir(parents=True, exist_ok=True)

VENDORS = {
    "pdf-lib.min.js": "https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js",
    "pdf.min.js": "https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.min.js",
    "pdf.worker.min.js": "https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js",
    "pptxgen.bundle.js": "https://cdn.jsdelivr.net/gh/gitbrent/pptxgenjs@3.12.0/dist/pptxgen.bundle.js",
    "xlsx.full.min.js": "https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js",
    "mammoth.browser.min.js": "https://cdn.jsdelivr.net/npm/mammoth@1.11.0/mammoth.browser.min.js",
    "docx.iife.js": "https://cdn.jsdelivr.net/npm/docx@9.10.0/dist/index.iife.js",
    "jspdf.umd.min.js": "https://cdn.jsdelivr.net/npm/jspdf@3.0.1/dist/jspdf.umd.min.js",
    "jszip.min.js": "https://cdn.jsdelivr.net/npm/jszip@3.10.2/dist/jszip.min.js",
    "fabric.min.js": "https://cdn.jsdelivr.net/npm/fabric@5.3.0/dist/fabric.min.js",
    "html5-qrcode.min.js": "https://cdnjs.cloudflare.com/ajax/libs/html5-qrcode/2.3.9/html5-qrcode.min.js",
    "qrcode.min.js": "https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js",
    "opencv.js": "https://docs.opencv.org/4.9.0/opencv.js"
}

headers = {"User-Agent": "Mozilla/5.0"}

for filename, url in VENDORS.items():
    dest = VENDOR_DIR / filename
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"[SKIP] {filename}")
        continue
    print(f"[GET]  {filename} ...")
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=90) as resp:
        dest.write_bytes(resp.read())
    print(f"[OK]   {filename} ({dest.stat().st_size // 1024} KB)")

print("\nAll self-hosted libraries downloaded cleanly!")