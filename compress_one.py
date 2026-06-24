# -*- coding: utf-8 -*-
"""把单张图片压缩到指定大小。"""
from PIL import Image
from pathlib import Path

SRC = Path(r"C:\Users\Administrator\Desktop\123\_original\6.png")
OUT = Path(r"C:\Users\Administrator\Desktop\123\6.jpg")
TARGET = 400 * 1024

img = Image.open(SRC)
if img.mode in ("RGBA", "LA", "P"):
    img = img.convert("RGBA")
    bg = Image.new("RGB", img.size, (255, 255, 255))
    bg.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
    img = bg
else:
    img = img.convert("RGB")

lo, hi = 20, 95
best_q = None
while lo <= hi:
    mid = (lo + hi) // 2
    img.save(OUT, "JPEG", quality=mid, optimize=True, progressive=True)
    sz = OUT.stat().st_size
    if sz <= TARGET:
        best_q = mid
        lo = mid + 1
    else:
        hi = mid - 1

# 若最高质量仍超限，缩小尺寸
if best_q is None:
    scale = 0.9
    while scale > 0.1:
        new_w = int(img.width * scale)
        new_h = int(img.height * scale)
        small = img.resize((new_w, new_h), Image.LANCZOS)
        small.save(OUT, "JPEG", quality=70, optimize=True, progressive=True)
        if OUT.stat().st_size <= TARGET:
            best_q = 70
            break
        scale -= 0.1

sz = OUT.stat().st_size
print(f"q={best_q}  {sz/1024:.0f}KB  {'OK' if sz <= TARGET else 'FAIL'}")
