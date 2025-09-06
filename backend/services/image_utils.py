# Image Utilities Service
# Utilities for image processing and manipulation
from PIL import Image, ImageDraw
from typing import List
from backend.models.game_state import ImageRef

def stitch_panels(images: List[ImageRef], captions: List[str]) -> Image.Image:
    imgs = [Image.open(ref.path).convert("RGB") for ref in images]
    # 2x2 grid (pad if fewer)
    while len(imgs) < 4:
        imgs.append(Image.new("RGB", imgs[0].size, (255,255,255)))
        captions.append("")
    w, h = imgs[0].size
    canvas = Image.new("RGB", (w*2, h*2), (255,255,255))
    positions = [(0,0), (w,0), (0,h), (w,h)]
    draw = ImageDraw.Draw(canvas)
    for i, (img, pos) in enumerate(zip(imgs[:4], positions)):
        canvas.paste(img, pos)
        draw.rectangle([pos[0], pos[1], pos[0]+w-1, pos[1]+40], fill=(0,0,0,80))
        draw.text((pos[0]+12, pos[1]+12), captions[i][:64])
    return canvas
