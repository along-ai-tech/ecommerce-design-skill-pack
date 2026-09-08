# -*- coding: utf-8 -*-
"""
产品主图 + 详情图 流水线模板脚本（product-image-pipeline skill）
换产品只需改下方 CONFIG 区；结构/排版/切片逻辑勿动。
输出：<folder>/升级版/ 下 6 张主图(800x800) + N 片详情图(750宽,每片<=1500) + 全图；zip 打包到上级目录。
运行：cd <产品目录> && python build_product_images.py
"""
import os, glob, zipfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ==================== CONFIG 区（每次只改这里） ====================
CONFIG = {
    # 目录：实拍图所在 = 输出目录
    "folder": r"E:\AI产品主图和祥情图生成\古浪县黄西红柿",

    # 产品信息
    "product_name": "古浪县黄西红柿",              # 产品名（主图1/详情亮相/页脚）
    "origin": "甘肃武威 · 沙地种植 · 八十年代老品种",  # 产地/身份一句话
    "price": "￥39.9 / 5斤",                       # 价格（主图5 + 详情促销）
    "slogan_top": "现摘现发 · 一口回到小时候",        # 主图2 顶部横幅
    "sell_point_1": "浓郁柿子味",                   # 主图2 大字卖点
    "sell_point_2": "沙瓤细腻  汁水饱满",           # 主图2 副卖点
    "scene_title": "甘肃古浪 · 沙漠绿洲",            # 主图3 产地标题
    "scene_sub": ["昼夜温差大  糖分足", "沙地种植  自然成熟"],  # 主图3 副文案
    "detail_title": "沙瓤细腻  看得见",              # 主图4 标题
    "detail_sub": "一口爆汁  酸甜适中",              # 主图4 副文案
    "spec_head": "5斤装  约 18-22 个",              # 主图5 规格标题
    "spec_sub": ["新鲜采摘  产地直发", "下单后 48 小时内发货"],  # 主图5 副文案
    "trust_line1": "产地合作社直发",                 # 主图6 信任标题
    "trust_line2": "坏果包赔 · 不满意全额退",
    "trust_line3": "古浪县农芝语农牧专业合作社",
    "cta": "限时直发 · 当天采摘",                   # 主图6 底部 CTA

    # 图片映射：放实拍图文件名（都在 folder 下）
    "images": {
        "white": "10.jpg",      # 白底单果照 → 主图1 / 详情亮相
        "scene": "6.jpg",       # 产地/环境照 → 主图3
        "detail": "4.jpg",      # 细节/切开特写 → 主图4 / 详情细节
        "harvest": "9.jpg",     # 丰收/装箱照 → 主图5 / 详情规格
        "trust": "2.jpg",       # 合作社/包装信任照 → 主图6 / 详情首屏+信任
        "usage": "5.jpg",       # 场景/吃法照 → 详情场景
        "cut": "3.jpg",         # 掰开/切开照 → 详情卖点
        "compare_img": "8.jpg", # 对比照 → 详情对比
    },

    # 详情图 6 规格表
    "specs": [
        ("净含量", "5斤装 (约 18-22 个)"),
        ("产地", "甘肃武威古浪县"),
        ("品种", "八十年代老品种 (非杂交)"),
        ("包装", "泡沫箱 + 气柱 鲜护到家"),
    ],
    # 详情图 7 对比行
    "compare_rows": [
        ("口感", "寡淡没味", "浓郁柿子味"),
        ("瓤质", "硬邦邦", "沙瓤细腻"),
        ("种植", "大棚催熟", "沙地自然熟"),
    ],
    # 详情图 5 吃法 chips
    "usage_chips": ["空口吃", "沙拉", "炖汤", "做菜"],
    # 详情图 9 保障卡：图标字/标题/说明(可\n换行)
    "guarantee": [
        ("保", "坏果包赔", "运输破损/坏果\n全额补发或退款"),
        ("快", "48h 发货", "下单后48小时内\n采摘发出"),
        ("退", "不满意退", "不好吃不要钱\n放心尝"),
    ],
    # 页脚
    "footer_line1": "古浪县黄西红柿 · 合作社直供",
    "footer_line2": "沙漠绿洲 · 沙地老品种 · 现摘现发",
    # 品牌角标文字（主图左上角）
    "badge": "合作社直供 · 现摘现发",
    # 促销段小字
    "promo_sub": "今天下单  48h 内采摘发出",
    "promo_note": "库存有限  售完即止",
}

# ==================== 色板（风格不符可改） ====================
RED    = (198, 40, 24)
DEEPRED = (160, 26, 14)
GOLD   = (250, 186, 30)
GOLDD  = (196, 130, 12)
CREAM  = (255, 247, 235)
INK    = (74, 50, 34)
DARK   = (56, 36, 24)
WHITE  = (255, 255, 255)
GRAY   = (150, 128, 112)
MOSS   = (110, 150, 60)
SOFT   = (252, 236, 210)

# ==================== 以下为排版逻辑，勿动 ====================
BASE = CONFIG["folder"]
OUT = os.path.join(BASE, "升级版")
os.makedirs(OUT, exist_ok=True)
IMG = CONFIG["images"]
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BLD = r"C:\Windows\Fonts\msyhbd.ttc"

def F(s, bold=False):
    return ImageFont.truetype(FONT_BLD if bold else FONT_REG, s)

def load(n):
    return Image.open(os.path.join(BASE, n)).convert("RGB")

def cover(im, w, h):
    iw, ih = im.size
    s = max(w / iw, h / ih)
    im = im.resize((int(iw * s), int(ih * s)), Image.LANCZOS)
    x, y = (im.size[0] - w) // 2, (im.size[1] - h) // 2
    return im.crop((x, y, x + w, y + h))

def contain(im, w, h, bg=WHITE):
    iw, ih = im.size
    s = min(w / iw, h / ih)
    im = im.resize((int(iw * s), int(ih * s)), Image.LANCZOS)
    c = Image.new("RGB", (w, h), bg)
    c.paste(im, ((w - im.size[0]) // 2, (h - im.size[1]) // 2))
    return c

def tsize(d, t, font):
    bb = d.textbbox((0, 0), t, font=font)
    return bb[2] - bb[0], bb[3] - bb[1]

def tcenter(d, cx, cy, t, font, fill):
    tw, th = tsize(d, t, font)
    d.text((cx - tw // 2, cy - th // 2 - 3), t, font=font, fill=fill)

def tcenter_outline(d, cx, cy, t, font, fill, outline, ow=4):
    for dx in range(-ow, ow + 1):
        for dy in range(-ow, ow + 1):
            if dx * dx + dy * dy <= ow * ow:
                tcenter(d, cx + dx, cy + dy, t, font, outline)
    tcenter(d, cx, cy, t, font, fill)

def rounded_shadow(w, h, radius=18, offset=(0, 8), blur=12, fill=WHITE, alpha=70):
    pad = blur * 2 + 10
    W2, H2 = w + pad * 2, h + pad * 2
    sh = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([pad + offset[0], pad + offset[1],
                          pad + offset[0] + w, pad + offset[1] + h],
                         radius=radius, fill=(30, 18, 8, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, w, h], radius=radius, fill=fill)
    sh.alpha_composite(card, (pad, pad))
    return sh, pad

def paste_card(bg, img_rgba, x, y):
    bg.paste(img_rgba, (x, y), img_rgba)

def brand_badge(img, text=None, pos="tl"):
    text = text or CONFIG["badge"]
    d = ImageDraw.Draw(img)
    font = F(26, True)
    tw, th = tsize(d, text, font)
    pad = 20
    h = 58
    w = tw + pad * 2
    x0, y0 = (18, 18) if pos == "tl" else (img.size[0] - w - 18, 18)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h // 2, fill=RED)
    d.text((x0 + pad, y0 + (h - th) // 2 - 3), text, font=font, fill=WHITE)

def dark_band(img, h, y0, alpha=150):
    band = Image.new("RGBA", (img.size[0], h), (20, 10, 5, alpha))
    rgb = img.convert("RGBA")
    rgb.alpha_composite(band, (0, y0))
    return rgb.convert("RGB")

# ---------- 主图 6 张 ----------
def main_1():
    canvas = Image.new("RGB", (800, 800), WHITE)
    product = contain(load(IMG["white"]), 640, 500)
    card, pad = rounded_shadow(660, 520, radius=24, offset=(0, 10), blur=14, fill=WHITE)
    canvas.paste(card, (800 - 660 - pad * 2, 40), card)
    canvas.paste(product, (800 - 660 - pad * 2 + 10, 50))
    brand_badge(canvas, "古浪县农芝语合作社")
    info, pad2 = rounded_shadow(680, 150, radius=20, offset=(0, 8), blur=12, fill=CREAM, alpha=80)
    canvas.paste(info, (800 - 680 - pad2 * 2, 610), info)
    d = ImageDraw.Draw(canvas)
    tcenter(d, 400, 660, CONFIG["product_name"], F(48, True), RED)
    tcenter(d, 400, 715, CONFIG["origin"], F(22, False), INK)
    d.line([(310, 742), (490, 742)], fill=GOLD, width=3)
    canvas.save(os.path.join(OUT, "主图_01_白底全景.jpg"), quality=93)

def main_2():
    canvas = Image.new("RGB", (800, 800), WHITE)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([0, 0, 800, 130], radius=0, fill=RED)
    tcenter_outline(d, 400, 65, CONFIG["slogan_top"], F(40, True), WHITE, DEEPRED, 3)
    product = contain(load(IMG["white"]), 560, 520)
    card, pad = rounded_shadow(580, 540, radius=24, offset=(0, 10), blur=14, fill=WHITE)
    canvas.paste(card, (800 - 580 - pad * 2, 150), card)
    canvas.paste(product, (800 - 580 - pad * 2 + 10, 160))
    d.rounded_rectangle([40, 690, 760, 780], radius=16, fill=SOFT)
    tcenter_outline(d, 400, 735, CONFIG["sell_point_1"], F(42, True), GOLD, RED, 2)
    tcenter(d, 400, 785, CONFIG["sell_point_2"], F(22, False), INK)
    brand_badge(canvas)
    canvas.save(os.path.join(OUT, "主图_02_核心卖点.jpg"), quality=93)

def main_3():
    img = cover(load(IMG["scene"]), 800, 800)
    img = dark_band(img, 260, 540, 165)
    d = ImageDraw.Draw(img)
    tcenter_outline(d, 400, 640, CONFIG["scene_title"], F(48, True), WHITE, DARK, 4)
    tcenter(d, 400, 700, CONFIG["scene_sub"][0], F(28, False), WHITE)
    tcenter(d, 400, 745, CONFIG["scene_sub"][1], F(28, False), WHITE)
    brand_badge(img, "产地直发")
    d.rounded_rectangle([0, 780, 800, 800], fill=RED)
    img.save(os.path.join(OUT, "主图_03_产地场景.jpg"), quality=93)

def main_4():
    img = cover(load(IMG["detail"]), 800, 800)
    img = dark_band(img, 220, 580, 165)
    d = ImageDraw.Draw(img)
    tcenter_outline(d, 400, 655, CONFIG["detail_title"], F(50, True), WHITE, DARK, 4)
    tcenter(d, 400, 720, CONFIG["detail_sub"], F(28, False), WHITE)
    d.rounded_rectangle([0, 780, 800, 800], fill=RED)
    tcenter(d, 400, 790, "老品种 · 非杂交", F(22, True), WHITE)
    img.save(os.path.join(OUT, "主图_04_沙瓤特写.jpg"), quality=93)

def main_5():
    img = cover(load(IMG["harvest"]), 800, 800)
    img = dark_band(img, 300, 500, 170)
    d = ImageDraw.Draw(img)
    tcenter_outline(d, 400, 575, CONFIG["spec_head"], F(46, True), WHITE, DARK, 4)
    tcenter(d, 400, 635, CONFIG["spec_sub"][0], F(26, False), WHITE)
    tcenter(d, 400, 670, CONFIG["spec_sub"][1], F(26, False), WHITE)
    tcenter_outline(d, 400, 745, CONFIG["price"], F(50, True), GOLD, RED, 4)
    brand_badge(img)
    img.save(os.path.join(OUT, "主图_05_规格丰收.jpg"), quality=93)

def main_6():
    img = cover(load(IMG["trust"]), 800, 800)
    img = dark_band(img, 230, 0, 165)
    img = dark_band(img, 220, 580, 170)
    d = ImageDraw.Draw(img)
    tcenter_outline(d, 400, 60, CONFIG["trust_line1"], F(44, True), WHITE, DARK, 4)
    tcenter(d, 400, 120, CONFIG["trust_line2"], F(24, False), WHITE)
    tcenter(d, 400, 160, CONFIG["trust_line3"], F(20, False), WHITE)
    d.rounded_rectangle([0, 720, 800, 800], fill=RED)
    tcenter_outline(d, 400, 760, CONFIG["cta"], F(34, True), WHITE, DEEPRED, 3)
    img.save(os.path.join(OUT, "主图_06_信任促销.jpg"), quality=93)

# ---------- 详情图 ----------
W = 750
BG = CREAM

def new_page(h):
    return Image.new("RGB", (W, h), BG)

def sec_title(d, y, text):
    d.rounded_rectangle([40, y, 56, y + 42], radius=8, fill=RED)
    d.text((76, y + 2), text, font=F(34, True), fill=INK)

def chip(d, cx, cy, text, w=150, h=54, fill=RED, tc=WHITE, fs=24):
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], radius=h // 2, fill=fill)
    tcenter(d, cx, cy, text, F(fs, True), tc)

def icon_circle(d, cx, cy, r, fill, t, fs=28, tc=WHITE):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    tcenter(d, cx, cy, t, F(fs, True), tc)

def sec_01():
    h = 480
    img = cover(load(IMG["trust"]), W, h)
    band = Image.new("RGBA", (W, h), (25, 12, 6, 165))
    rgb = img.convert("RGBA"); rgb.alpha_composite(band)
    out = rgb.convert("RGB")
    d = ImageDraw.Draw(out)
    tcenter(d, W // 2, 150, "市面上的西红柿", F(38, False), WHITE)
    tcenter_outline(d, W // 2, 215, "越来越没味道？", F(52, True), WHITE, RED, 4)
    d.line([(250, 265), (500, 265)], fill=GOLD, width=3)
    tcenter(d, W // 2, 300, "那是你没尝过  " + CONFIG["product_name"], F(24, False), WHITE)
    tcenter_outline(d, W // 2, 370, "沙漠绿洲 · 沙地老品种", F(30, True), GOLD, DARK, 3)
    tcenter(d, W // 2, 415, "一口回到小时候", F(30, True), WHITE)
    return out

def sec_02():
    h = 620
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "产品亮相")
    product = contain(load(IMG["white"]), 440, 440)
    card, pad = rounded_shadow(460, 460, radius=26, offset=(0, 10), blur=14, fill=WHITE)
    paste_card(pg, card, (W - 460 - pad * 2) // 2, 130)
    pg.paste(product, ((W - 460 - pad * 2) // 2 + 10, 140))
    tcenter(d, W // 2, 560, CONFIG["product_name"], F(40, True), RED)
    tcenter(d, W // 2, 600, CONFIG["origin"], F(22, False), INK)
    return pg

def sec_03():
    h = 620
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "核心卖点")
    img = cover(load(IMG["cut"]), 670, 380)
    card, pad = rounded_shadow(670, 380, radius=22, offset=(0, 8), blur=12, fill=WHITE)
    paste_card(pg, card, (W - 670 - pad * 2) // 2, 120)
    pg.paste(img, ((W - 670 - pad * 2) // 2 + 5, 125))
    d = ImageDraw.Draw(pg)
    tcenter(d, W // 2, 545, CONFIG["sell_point_1"] + "  掰开就闻到", F(32, True), RED)
    icon_circle(d, 150, 585, 26, RED, "香")
    icon_circle(d, 375, 585, 26, GOLDD, "甜")
    icon_circle(d, 600, 585, 26, MOSS, "沙")
    return pg

def sec_04():
    h = 560
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "实拍细节")
    img = cover(load(IMG["detail"]), 670, 400)
    card, pad = rounded_shadow(670, 400, radius=22, offset=(0, 8), blur=12, fill=WHITE)
    paste_card(pg, card, (W - 670 - pad * 2) // 2, 110)
    pg.paste(img, ((W - 670 - pad * 2) // 2 + 5, 115))
    d = ImageDraw.Draw(pg)
    tcenter(d, W // 2, 535, CONFIG["sell_point_2"], F(30, True), RED)
    return pg

def sec_05():
    h = 580
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "产地直发 · 吃法多样")
    img = cover(load(IMG["usage"]), 670, 400)
    card, pad = rounded_shadow(670, 400, radius=22, offset=(0, 8), blur=12, fill=WHITE)
    paste_card(pg, card, (W - 670 - pad * 2) // 2, 110)
    pg.paste(img, ((W - 670 - pad * 2) // 2 + 5, 115))
    d = ImageDraw.Draw(pg)
    chips = CONFIG["usage_chips"]
    fills = [RED, GOLDD, MOSS, DARK]
    cx0 = [130, 290, 460, 620][:len(chips)]
    for i, c in enumerate(chips):
        chip(d, cx0[i], 525, c, 140, 52, fills[i % len(fills)])
    return pg

def sec_06():
    h = 660
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "规格参数")
    img = cover(load(IMG["harvest"]), 670, 300)
    card, pad = rounded_shadow(670, 300, radius=22, offset=(0, 8), blur=12, fill=WHITE)
    paste_card(pg, card, (W - 670 - pad * 2) // 2, 115)
    pg.paste(img, ((W - 670 - pad * 2) // 2 + 5, 120))
    d = ImageDraw.Draw(pg)
    table, pad3 = rounded_shadow(670, 210, radius=16, offset=(0, 6), blur=10, fill=WHITE, alpha=80)
    paste_card(pg, table, (W - 670 - pad3 * 2) // 2, 435)
    y = 450
    for k, v in CONFIG["specs"]:
        d.text((52, y), k, font=F(22, True), fill=INK)
        d.text((200, y), v, font=F(22, False), fill=INK)
        y += 44
    return pg

def sec_07():
    h = 640
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "对比看差异")
    img = cover(load(IMG["compare_img"]), 670, 300)
    card, pad = rounded_shadow(670, 300, radius=22, offset=(0, 8), blur=12, fill=WHITE)
    paste_card(pg, card, (W - 670 - pad * 2) // 2, 110)
    pg.paste(img, ((W - 670 - pad * 2) // 2 + 5, 115))
    d = ImageDraw.Draw(pg)
    c1, p1 = rounded_shadow(300, 190, radius=16, offset=(0, 6), blur=10, fill=(240, 240, 240), alpha=80)
    c2, p2 = rounded_shadow(300, 190, radius=16, offset=(0, 6), blur=10, fill=SOFT, alpha=90)
    paste_card(pg, c1, 40, 430)
    paste_card(pg, c2, 410, 430)
    d = ImageDraw.Draw(pg)
    tcenter(d, 190, 455, "普通西红柿", F(24, True), GRAY)
    tcenter(d, 560, 455, CONFIG["product_name"].replace("古浪县", "古浪"), F(24, True), RED)
    y = 490
    for k, a, b in CONFIG["compare_rows"]:
        tcenter(d, 80, y, k, F(18, True), INK)
        tcenter(d, 205, y, a, F(18, False), GRAY)
        tcenter(d, 565, y, b, F(18, True), RED)
        y += 36
    return pg

def sec_08():
    h = 560
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "合作社直发 · 品质保障")
    img = cover(load(IMG["trust"]), 670, 400)
    card, pad = rounded_shadow(670, 400, radius=22, offset=(0, 8), blur=12, fill=WHITE)
    paste_card(pg, card, (W - 670 - pad * 2) // 2, 110)
    pg.paste(img, ((W - 670 - pad * 2) // 2 + 5, 115))
    d = ImageDraw.Draw(pg)
    tcenter(d, W // 2, 535, CONFIG["trust_line3"], F(24, True), RED)
    return pg

def sec_09():
    h = 380
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    sec_title(d, 55, "我们的承诺")
    fills = [RED, GOLDD, MOSS]
    x = 42
    for i, (t, title, sub) in enumerate(CONFIG["guarantee"]):
        col = fills[i % len(fills)]
        card, pad = rounded_shadow(206, 220, radius=18, offset=(0, 6), blur=10, fill=WHITE, alpha=85)
        paste_card(pg, card, x, 115)
        icon_circle(d, x + 103, 175, 30, col, t, 30)
        tcenter(d, x + 103, 235, title, F(26, True), INK)
        yy = 275
        for ln in sub.split("\n"):
            tcenter(d, x + 103, yy, ln, F(18, False), GRAY)
            yy += 28
        x += 222
    return pg

def sec_10():
    h = 300
    pg = Image.new("RGB", (W, h), RED)
    d = ImageDraw.Draw(pg)
    d.line([(0, 118), (W, 118)], fill=DEEPRED, width=3)
    tcenter_outline(d, W // 2, 70, "产地直发 · 限时优惠", F(36, True), WHITE, DEEPRED, 3)
    tcenter_outline(d, W // 2, 165, CONFIG["price"] + "装", F(58, True), GOLD, DEEPRED, 5)
    tcenter(d, W // 2, 230, CONFIG["promo_sub"], F(22, False), WHITE)
    tcenter(d, W // 2, 268, CONFIG["promo_note"], F(20, False), WHITE)
    return pg

def sec_footer():
    h = 130
    pg = new_page(h)
    d = ImageDraw.Draw(pg)
    d.line([(200, 40), (550, 40)], fill=GOLD, width=2)
    tcenter(d, W // 2, 65, CONFIG["footer_line1"], F(22, True), INK)
    tcenter(d, W // 2, 100, CONFIG["footer_line2"], F(18, False), GRAY)
    return pg

def build_detail():
    parts = [sec_01(), sec_02(), sec_03(), sec_04(), sec_05(),
             sec_06(), sec_07(), sec_08(), sec_09(), sec_10(), sec_footer()]
    total = sum(p.size[1] for p in parts)
    full = Image.new("RGB", (W, total), BG)
    y = 0
    for p in parts:
        full.paste(p, (0, y)); y += p.size[1]
    full.save(os.path.join(OUT, "详情图_全图.jpg"), quality=90)
    slice_h = 1500
    idx, yy, files = 1, 0, []
    while yy < total:
        h2 = min(slice_h, total - yy)
        s = full.crop((0, yy, W, yy + h2))
        p = os.path.join(OUT, f"详情图_{idx:02d}.jpg")
        s.save(p, quality=90)
        files.append(p); idx += 1; yy += h2
    return files, full.size

def package():
    zip_path = os.path.join(os.path.dirname(BASE), f"{CONFIG['product_name']}_主图+详情图_升级版.zip")
    files = sorted(glob.glob(os.path.join(OUT, "主图_*.jpg")) + glob.glob(os.path.join(OUT, "详情图_*.jpg")))
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, os.path.basename(f))
    return zip_path, files

if __name__ == "__main__":
    main_1(); main_2(); main_3(); main_4(); main_5(); main_6()
    print("[OK] 主图 x6")
    slices, (dw, dh) = build_detail()
    print(f"[OK] 详情图 {dw}x{dh} 切 {len(slices)} 片")
    zp, files = package()
    print(f"[OK] zip: {zp}  共 {len(files)} 个 JPG")
