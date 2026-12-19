# Full-screen boards (rules.infographic_fullscreen) for the Aramco IPO episode.
# 720x1280, RTL via raqm, content inside x 60..660 and y 190..810 (IG safe zones).
# Colors: red = price, gold = free (bonus) shares, green = dividends.
import sys
from PIL import Image, ImageDraw, ImageFont
F = '/home/user/Advisers/tools/studio/fonts/'
W, H = 720, 1280
B = lambda s: ImageFont.truetype(F + 'PlexArabic-Bold.ttf', s)
M = lambda s: ImageFont.truetype(F + 'PlexArabic-Medium.ttf', s)
NAVY = (14, 30, 44); GOLD = (255, 200, 60); RED = (222, 72, 72); GREEN = (56, 180, 104)
SLATE = (36, 58, 78); WHITE = (255, 255, 255); MUTE = (170, 200, 212)


def base():
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(14 + 10 * t), int(30 + 12 * t), int(44 + 18 * t)))
    return im, d


def ct(d, x, y, txt, f, fill=WHITE):
    d.text((x, y), txt, font=f, fill=fill, anchor='mm', direction='rtl', language='ar')


def nt(d, x, y, txt, f, fill=WHITE):  # numbers / latin, left-to-right
    d.text((x, y), txt, font=f, fill=fill, anchor='mm')


def header(d, a, b=None, col=GOLD):
    ct(d, 360, 228, a, B(44))
    if b:
        ct(d, 360, 284, b, B(40), col)


def board03(out):  # price board
    im, d = base()
    header(d, 'سهم أرامكو', 'من الاكتتاب للحين')
    for cx, lab, val in [(520, 'الاكتتاب 2019', '32'), (200, 'الحين', '26.4')]:
        d.rounded_rectangle([cx - 140, 350, cx + 140, 560], radius=28, fill=SLATE)
        ct(d, cx, 395, lab, M(28), MUTE)
        nt(d, cx, 470, val, B(84)); ct(d, cx, 530, 'ريال', M(26), MUTE)
    d.polygon([(330, 455), (390, 425), (390, 485)], fill=RED)  # arrow pointing left (to "now")
    d.rounded_rectangle([210, 600, 510, 690], radius=24, fill=RED)
    nt(d, 360, 645, '-17%  ?', B(54))
    ct(d, 360, 745, 'هذي القصة كلها؟', B(34), GOLD)
    im.save(out)


def board04(out):  # free shares 100 -> 110 -> 121
    im, d = base()
    header(d, 'أسهم مجانية مرتين', 'كل 10 أسهم = سهم هدية')
    rows = [('قبل', 10, 0, '100 سهم'), ('2022', 10, 1, '110 سهم'), ('2023', 10, 2, '121 سهم')]
    y = 350
    for lab, n, g, tot in rows:
        ct(d, 640, y + 38, lab, B(28), GOLD if g else MUTE)
        x = 585
        for i in range(n + g):
            col = GOLD if i >= n else (90, 130, 160)
            d.rounded_rectangle([x - 34, y + 10, x - 4, y + 66], radius=6, fill=col)
            x -= 38
        nt(d, 110, y + 38, '', B(10))
        y += 100
        ct(d, 360, y - 16, tot, B(30), WHITE)
        y += 40
    ct(d, 360, 790, 'الذهبي = سهم هدية', M(28), GOLD)
    im.save(out)


def board05(out):  # balance: money did not shrink
    im, d = base()
    header(d, 'فلوسك ما نقصت', 'أسهم أكثر × سعر أقل')
    d.line([(360, 360), (360, 640)], fill=MUTE, width=8)
    d.polygon([(320, 660), (400, 660), (360, 620)], fill=MUTE)
    d.line([(150, 380), (570, 380)], fill=MUTE, width=8)
    for cx, a, b in [(540, 'يوم الاكتتاب', 'ألف ريال'), (180, 'الحين', 'حوالي ألف ريال')]:
        d.line([(cx, 380), (cx, 450)], fill=MUTE, width=4)
        d.rounded_rectangle([cx - 135, 450, cx + 135, 600], radius=26, fill=SLATE, outline=GOLD, width=4)
        ct(d, cx, 495, a, M(28), MUTE); ct(d, cx, 555, b, B(40))
    ct(d, 360, 730, '= نفس الفلوس تقريباً', B(36), GOLD)
    im.save(out)


def board06(out):  # dividends piggy bank
    im, d = base()
    header(d, 'توزيعات كل ثلاث شهور', 'سبع سنين', GREEN)
    years = ['2020', '2021', '2022', '2023', '2024', '2025', '2026']
    x0 = 600
    for i, yr in enumerate(years):
        x = x0 - i * 80
        h = [6, 6, 6, 8, 10, 7, 7][i]
        for k in range(h):
            d.ellipse([x - 26, 600 - k * 22 - 18, x + 26, 600 - k * 22 + 8], fill=GREEN, outline=(30, 120, 70), width=3)
        nt(d, x, 640, yr, M(22), MUTE)
    d.rounded_rectangle([150, 690, 570, 790], radius=26, fill=GREEN)
    ct(d, 360, 740, 'حوالي 360 ريال نقد', B(42))
    im.save(out)


def board07(out):  # the full sum
    im, d = base()
    header(d, 'ألف ريال بالاكتتاب', 'كم صارت؟')
    rows = [('قيمة الأسهم الحين', '~1,000', SLATE), ('توزيعات نقد', '+ ~360', GREEN)]
    y = 340
    for lab, val, bg in rows:
        d.rounded_rectangle([90, y, 630, y + 100], radius=24, fill=bg)
        ct(d, 470, y + 50, lab, M(30)); nt(d, 190, y + 50, val, B(44))
        y += 120
    d.rounded_rectangle([90, y + 10, 630, y + 140], radius=28, fill=GOLD)
    ct(d, 470, y + 75, 'المجموع', B(34), NAVY); nt(d, 210, y + 55, '~1,360', B(52), NAVY)
    nt(d, 210, y + 108, '+36%', B(32), NAVY)
    ct(d, 430, y + 200, 'لو تطالع السعر بس:', M(28), RED); nt(d, 230, y + 200, '-17%', B(30), RED)
    im.save(out)


def board08(out):  # dividends not fixed
    im, d = base()
    header(d, 'التوزيعات مو ثابتة', 'كل التوزيعات بالسنة (مليار $)')
    for cx, yr, v, col in [(470, '2024', 124, GREEN), (250, '2025', 85, (120, 170, 140))]:
        top = 700 - int(v * 2.6)
        d.rounded_rectangle([cx - 70, top, cx + 70, 700], radius=16, fill=col)
        nt(d, cx, top - 34, str(v), B(46)); nt(d, cx, 735, yr, B(30), MUTE)
    d.rounded_rectangle([150, 760, 330, 810], radius=18, fill=RED)
    nt(d, 240, 785, '-31%', B(32))
    im.save(out)


o = sys.argv[1]
board03(o + '/board_03.png'); board04(o + '/board_04.png'); board05(o + '/board_05.png')
board06(o + '/board_06.png'); board07(o + '/board_07.png'); board08(o + '/board_08.png')
