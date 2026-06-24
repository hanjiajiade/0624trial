# -*- coding: utf-8 -*-
"""压缩目录下所有图片，使每张不超过 600KB。

策略：
1. 先尝试 PNG 优化（pngquant 风格的降色深）
2. 若仍超限，转成 JPEG（高质量基线）并逐步降质直到 < 目标大小
3. 原图备份到 _original 子目录
"""

import os
import shutil
import sys
from pathlib import Path
from PIL import Image

TARGET_DIR = Path(r"C:\Users\Administrator\Desktop\123")
MAX_BYTES = 400 * 1024  # 400KB
BACKUP_DIR = TARGET_DIR / "_original"

IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff"}


def compress_one(src: Path) -> tuple[Path, int, int, str]:
    """压缩单张图。返回 (输出路径, 原大小, 新大小, 方式说明)。"""
    orig_size = src.stat().st_size
    if orig_size <= MAX_BYTES:
        return src, orig_size, orig_size, "已达标，跳过"

    # 备份原图
    BACKUP_DIR.mkdir(exist_ok=True)
    backup = BACKUP_DIR / src.name
    if not backup.exists():
        shutil.copy2(src, backup)

    img = Image.open(src)
    # 统一转 RGB（去掉 alpha 通道，JPEG 不支持透明）
    if img.mode in ("RGBA", "LA", "P"):
        # 先转 RGBA 再合成白底，避免透明区域变黑
        img = img.convert("RGBA")
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
        img = bg
    else:
        img = img.convert("RGB")

    # 方式 1：尝试 PNG 优化（降色深）
    out_png = src.with_suffix(".png") if src.suffix.lower() == ".png" else src
    try:
        img.save(out_png, "PNG", optimize=True)
        if out_png.stat().st_size <= MAX_BYTES:
            return out_png, orig_size, out_png.stat().st_size, "PNG 优化"
    except Exception:
        pass

    # 方式 2：转 JPEG，二分查找最低质量
    # 保留原文件名但改扩展名为 .jpg（如果是 png）
    out_jpg = src.with_suffix(".jpg")
    lo, hi = 20, 95
    best_q = None
    best_size = None
    while lo <= hi:
        mid = (lo + hi) // 2
        img.save(out_jpg, "JPEG", quality=mid, optimize=True, progressive=True)
        sz = out_jpg.stat().st_size
        if sz <= MAX_BYTES:
            best_q = mid
            best_size = sz
            lo = mid + 1  # 尝试更高质量
        else:
            hi = mid - 1

    if best_q is not None:
        # 成功，若原图是 png 且生成了 jpg，删掉原 png
        if src.suffix.lower() == ".png" and out_jpg.exists() and out_jpg != src:
            src.unlink()
        return out_jpg, orig_size, best_size, f"JPEG q={best_q}"

    # 兜底：用最低质量 20 仍超限，再缩小尺寸
    if best_size is None:
        # 降质量到 20 还不行，开始缩小尺寸
        scale = 0.9
        while scale > 0.1:
            new_w = int(img.width * scale)
            new_h = int(img.height * scale)
            small = img.resize((new_w, new_h), Image.LANCZOS)
            small.save(out_jpg, "JPEG", quality=60, optimize=True, progressive=True)
            sz = out_jpg.stat().st_size
            if sz <= MAX_BYTES:
                if src.suffix.lower() == ".png" and out_jpg.exists() and out_jpg != src:
                    src.unlink()
                return out_jpg, orig_size, sz, f"缩放{int(scale*100)}% + JPEG q=60"
            scale -= 0.1

    return out_jpg, orig_size, out_jpg.stat().st_size, "无法达标，已最小化"


def main():
    print(f"目标目录: {TARGET_DIR}")
    print(f"大小上限: {MAX_BYTES/1024:.0f}KB")
    print("-" * 60)

    images = [f for f in sorted(TARGET_DIR.iterdir())
              if f.is_file() and f.suffix.lower() in IMG_EXTS]
    if not images:
        print("未找到图片")
        return

    print(f"找到 {len(images)} 张图片\n")

    total_orig = 0
    total_new = 0
    for src in images:
        try:
            out, orig, new, note = compress_one(src)
            total_orig += orig
            total_new += new
            status = "OK " if new <= MAX_BYTES else "FAIL"
            print(f"{status} {src.name}")
            print(f"     {orig/1024:7.0f}KB → {new/1024:7.0f}KB  ({note})")
        except Exception as e:
            print(f"ERR {src.name}: {e}")
        print()

    print("-" * 60)
    print(f"总计: {total_orig/1024/1024:.2f}MB → {total_new/1024/1024:.2f}MB")
    print(f"节省: {(total_orig-total_new)/1024/1024:.2f}MB ({(1-total_new/total_orig)*100:.0f}%)")
    if BACKUP_DIR.exists():
        print(f"\n原图备份在: {BACKUP_DIR}")


if __name__ == "__main__":
    main()
