from io import BytesIO
from PIL import Image, ImageOps
from fastapi import HTTPException
from app.core.config import MAX_BYTES, MAX_PIXELS

def decode(raw):
    if not raw or len(raw)>MAX_BYTES: raise HTTPException(413,'Image must be 1 byte to 10 MiB')
    try:
        with Image.open(BytesIO(raw)) as im:
            if im.format not in {'JPEG','PNG','WEBP'}: raise HTTPException(415,'Use JPEG, PNG or WebP')
            if im.width*im.height>MAX_PIXELS: raise HTTPException(413,'Maximum 20 megapixels')
            return ImageOps.exif_transpose(im).convert('RGB')
    except HTTPException: raise
    except (OSError,ValueError,Image.DecompressionBombError): raise HTTPException(422,'Invalid or corrupted image')
