from fastapi import FastAPI, UploadFile, File, HTTPException, Header
from fastapi.responses import Response
from rembg import remove
from PIL import Image
import io

# ======================================================
# KONFIGURASI API KEY
# ======================================================
API_KEY = "REMOVE_BG_API_KEY_123"  # bebas, nanti bisa diganti / generate

def verify_api_key(api_key: str):
    if api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

# ======================================================
# FASTAPI INIT
# ======================================================
app = FastAPI(
    title="Background Remover API",
    description="API remove background mandiri, mendukung HD dan resize hingga 4K.",
    version="1.0.0"
)

# ======================================================
# Helper: Resize ke HD (tanpa pecah)
# ======================================================
def resize_image(image: Image.Image, max_size: int):
    w, h = image.size
    scale = max_size / max(w, h)
    new_size = (int(w * scale), int(h * scale))
    return image.resize(new_size, Image.LANCZOS)

# ======================================================
# ENDPOINT 1 — Remove Background (Basic)
# ======================================================
@app.post("/remove")
async def remove_bg(
    file: UploadFile = File(...),
    api_key: str = Header(None)   # API Key dari header
):
    verify_api_key(api_key)

    try:
        img_bytes = await file.read()
        input_img = Image.open(io.BytesIO(img_bytes)).convert("RGBA")

        output = remove(input_img)

        out_bytes = io.BytesIO()
        output.save(out_bytes, "PNG", compress_level=0)  # kualitas maksimal
        out_bytes.seek(0)

        return Response(
            content=out_bytes.getvalue(),
            media_type="image/png"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error: {str(e)}"
        )

# ======================================================
# ENDPOINT 2 — Remove Background + Resize HD / 4K
# Contoh:
# POST /remove-hd?max_size=2048
# max_size: 1080 | 1440 | 2048 | 4096
# ======================================================
@app.post("/remove-hd")
async def remove_bg_hd(
    file: UploadFile = File(...),
    max_size: int = 2048,
    api_key: str = Header(None)
):
    verify_api_key(api_key)

    try:
        img_bytes = await file.read()
        input_img = Image.open(io.BytesIO(img_bytes)).convert("RGBA")

        # resize agar tetap jernih
        input_hd = resize_image(input_img, max_size)

        output = remove(input_hd)

        out_bytes = io.BytesIO()
        output.save(out_bytes, "PNG", compress_level=0)  # full quality
        out_bytes.seek(0)

        return Response(
            content=out_bytes.getvalue(),
            media_type="image/png"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error: {str(e)}"
        )
