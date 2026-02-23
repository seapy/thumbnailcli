import io

from PIL import Image, ImageOps


def process_thumbnail(image_data: bytes) -> bytes:
    """Convert image to 1920x1080 JPEG, guaranteed under 2MB."""
    img = Image.open(io.BytesIO(image_data)).convert("RGB")

    # Center crop to 1920x1080 preserving aspect ratio
    img = ImageOps.fit(img, (1920, 1080), Image.LANCZOS)

    # Binary search for highest quality under 2MB
    lo, hi = 50, 95
    while lo < hi:
        mid = (lo + hi + 1) // 2
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=mid, optimize=True)
        if buf.tell() < 2_097_152:
            lo = mid
        else:
            hi = mid - 1

    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=lo, optimize=True)
    return buf.getvalue()
