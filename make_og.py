#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 2026 실업급여 모의계산기"""
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
OUT = "/workspace/work/unemployment-calc/og.png"


def f(size):
    return ImageFont.truetype(FONT, size)


def bold(d, xy, text, font, fill, anchor="la", sw=2):
    d.text(xy, text, font=font, fill=fill, anchor=anchor,
           stroke_width=sw, stroke_fill=fill)


img = Image.new("RGB", (W, H), "#0d2a4a")
d = ImageDraw.Draw(img)

top, bot = (13, 42, 74), (15, 122, 107)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 따뜻한 글로우
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(380, 0, -6):
    a = int(26 * (1 - r / 380))
    gd.ellipse([W - 130 - r, -180 - r, W - 130 + r, -180 + r], fill=(255, 176, 32, a))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

random.seed(5)
for _ in range(80):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.choice([1, 1, 1, 2])
    d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, random.randint(18, 60)))

# 상단 배지 — 문서+체크 아이콘
bx, by, bw, bh = 80, 56, 486, 54
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=27, fill=(255, 255, 255))
ix, iy = bx + 26, by + 11
d.rounded_rectangle([ix, iy, ix + 32, iy + 32], radius=5, fill="#0f7a6b")
d.rounded_rectangle([ix + 7, iy + 7, ix + 25, iy + 10], radius=1, fill="#ffffff")
d.rounded_rectangle([ix + 7, iy + 14, ix + 25, iy + 17], radius=1, fill="#ffffff")
d.rounded_rectangle([ix + 7, iy + 21, ix + 17, iy + 24], radius=1, fill="#ffffff")
d.text((bx + 72, by + bh / 2), "2026년 1월 1일 이후 이직 기준", font=f(24),
       fill="#0f6b5c", anchor="lm")

# 제목
bold(d, (78, 138), "실업급여 모의계산기", f(84), "#ffffff", sw=2)
d.text((82, 248), "퇴직 전 월급으로 하루 얼마씩, 총 얼마 받을까?", font=f(33), fill="#c6e2da")

# 결과 카드
cx, cy, cw, ch = 80, 322, 1040, 190
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, fill=(255, 255, 255, 24))
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, outline=(255, 255, 255, 58), width=2)
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

d.text((cx + 42, cy + 28), "2026년 1일 구직급여 (예시)", font=f(25), fill="#a9cfc7")
bold(d, (cx + 38, cy + 62), "66,048원", f(58), "#ffcf7a", sw=1)
d.text((cx + 46, cy + 148), "최저임금 하한액 · 주 7일 기준", font=f(24), fill="#bfe0d8")

d.line([(cx + 470, cy + 40), (cx + 470, cy + ch - 40)], fill=(255, 255, 255, 60), width=2)
d.text((cx + 512, cy + 34), "가입기간·나이에 따라", font=f(24), fill="#a9cfc7")
bold(d, (cx + 510, cy + 74), "120 ~ 270일", f(52), "#ffffff", sw=1)
d.text((cx + 512, cy + 140), "최대 1,783만 원 (270일 기준)", font=f(24), fill="#bfe0d8")

# 하단 브랜드
d.text((80, 566), "스마트픽 생활연구소  ·  smartpick-unemployment-calc.pages.dev", font=f(22), fill="#8fb7ae")

img.save(OUT, "PNG", optimize=True)
print("saved", img.size, OUT)
