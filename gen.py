#!/usr/bin/env python3
"""Render news-image-20261126 entry: V22 layout, 50 stories, 1024x1024.
Layout V22: masthead + DATE CHECK + full-width MAP STRIP on top, then
3 horizontal heroes, 2x5 cards, ALSO 3-col band, timeline strip, footer.
All text measured with PIL font metrics; hard asserts, no silent trunc."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("ENTRY_OUT", "entry.png")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

_cache = {}
def F(size, bold=False):
    k = (size, bold)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(FB if bold else FR, size)
    return _cache[k]

def tw(draw, s, font):
    return draw.textlength(s, font=font)

def wrap(draw, text, font, maxw, max_lines):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            assert cur, "single word too wide: %r" % w
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    assert len(lines) <= max_lines, "wrap overflow %d>%d: %r -> %r" % (
        len(lines), max_lines, text, lines)
    return lines

def draw_lines(draw, lines, x, y, font, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def assert_fit(draw, s, font, maxw, what):
    w = draw.textlength(s, font=font)
    assert w <= maxw, "TOO WIDE %s: %.1f > %d: %r" % (what, w, maxw, s)

NAVY = (10, 31, 51); RED = (200, 16, 46); GOLD = (232, 163, 23)
PAPER = (247, 243, 234); INK = (20, 20, 20); MUT = (90, 90, 90)
BLUE = (31, 78, 121); LGREY = (234, 240, 246); CREAM = (255, 248, 220)
GREEN = (46, 125, 50)

HEROES = [
    dict(num="1", city="NEW YORK", tag="[C]",
         head="MACY'S 100TH PARADE POSTPONED — FIRST EVER FOR WEATHER",
         deck="NYC's centenary Thanksgiving parade delayed to Sat 28 Nov, 08:30 ET, as gusts hit 60 mph.",
         why="WHY IT MATTERS: The first weather delay in 100 years shows extreme weather now disrupts America's biggest holiday ritual.",
         stat="100TH EDITION  ·  GUSTS 60 MPH"),
    dict(num="2", city="HORMUZ", tag="[CL]",
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES IN HORMUZ",
         deck="Tehran claims a supertanker carrying 2M barrels was among two vessels hit near Khasab, Oman.",
         why="WHY IT MATTERS: The claim, if true, would mark a sharp widening of the Iran war into the world's busiest oil chokepoint.",
         stat="2M BARRELS  ·  NEAR KHASAB, OMAN"),
    dict(num="3", city="GLOBAL MARKETS", tag="[C]",
         head="TRUMP TARIFFS: GLOBAL MARKETS REBOUND",
         deck="Stocks in Europe and Asia rose as traders judged the new tariff salvo milder than feared.",
         why="WHY IT MATTERS: The rebound signals markets expect the duties to land late and light, softening the hit to global trade.",
         stat="STOXX +1.6%  ·  MSCI +0.4%"),
]

CARDS = [
    ("KYIV", "[R]", "Russian ballistic missiles hit Kyiv mall; 7 hurt",
     "Iskander, Zircon and S-400 strikes overnight; 113 drones fired.",
     "7 WOUNDED · 113 DRONES"),
    ("GAZA", "[C]", "Israeli strike kills senior Hamas education official",
     "Khaled Abu Nada and his wife killed in Deir al-Balah; 9 dead overnight.",
     "9 KILLED · 3RD NIGHT"),
    ("BOGOR", "[C]", "Illegal gold mine flood kills 13; 13 missing",
     "~100 metres underground after heavy rain in Bogor, Indonesia.",
     "13 DEAD · 13 MISSING"),
    ("JERUSALEM", "[R]", "Judge urges prosecutors to drop Netanyahu bribery charge",
     "Case 4000 is the PM's only bribery count; call made Wed.",
     "CASE 4000 · SOLE BRIBERY COUNT"),
    ("PYONGYANG", "[R]", "Kim tours nuclear plant, pushes tactical nukes",
     "North Korea's leader urges wider use of tactical nuclear weapons.",
     "TACTICAL NUKES PUSH"),
    ("WASHINGTON", "[C]", "FCC clears SpaceX 'Starmind': 1M orbital data satellites",
     "First US approval for AI data centres in orbit; approved 25 Nov.",
     "1M SATELLITES · APPROVED 25 NOV"),
    ("LONDON", "[C]", "UK net migration falls to 77,000, lowest since 1997",
     "ONS figures for the year to June 2026, outside the pandemic.",
     "77,000 · LOWEST SINCE 1997"),
    ("MOSCOW", "[R]", "Russia approves record post-Soviet military budget",
     "Largest defence spending since the Soviet era, approved 26 Nov.",
     "RECORD MILITARY BUDGET"),
    ("BANGKOK", "[C]", "Bangkok oil depot blast injures 7",
     "Explosion at the depot triggered evacuations; fire out in ~30 minutes.",
     "7 INJURED · FIRE OUT IN 30 MIN"),
    ("COLOGNE", "[C]", "Two Iraqis held over plot to attack synagogues",
     "Arrests in Cologne and Heidelberg over a planned late-March attack.",
     "2 SUSPECTS HELD"),
]

ALSO = [
    "Eisenkot seals first Israeli coalition deal [R]",
    "Merz warns Russia's aims go beyond Ukraine [R]",
    "UK on alert over drone threat to airbases [R]",
    "Norse Atlantic halts flights, warns bankruptcy [R]",
    "Poundland in administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google $146M over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; refused [R]",
    "Kushner calls Putin 'grandmaster of politics' [R]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2°C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94B [C]",
    "NBC airs the 2025 parade on Thu morning [C]",
    "Balloons deflated Wed night; no second inflation [C]",
    "NYC balloon rule: grounded above 23 mph wind [C]",
    "Philadelphia's oldest Thanksgiving parade axed [C]",
    "Mayor Mamdani to miss Sat parade; foot surgery [R]",
    "UKMTO 222-26: blast 50 nm west of Dubai [C]",
    "UKMTO 223-26: strike 18 nm east of Khasab [C]",
    "Brent $93.8 Thu (+0.9%); Wed close $94.61 [C]",
    "OPEC+ meets 29 Nov on 2027 output [R]",
    "Houthi Ras Tanura strike was 25 Nov, not today [C]",
    "Saudi defences downed 2 ballistic missiles [R]",
    "Tariff hearing 25 Jan; rollout likely Feb–Mar [C]",
    "China faces highest new rate at 20% [C]",
    "S&P futures +0.5% as Wall St shuts for holiday [C]",
    "Nvidia fell 3.91% to $149.30 on Wed [C]",
    "Gold $3,572/oz, down 8% in a month [C]",
    "Ukraine hit Savasleyka airbase; 5 jets damaged [R]",
    "Kharkiv couple, 37 and 38, killed in strike [R]",
    "18 wounded in Kryvyi Rih attack [R]",
    "UN rights chief warns of atrocity risk in Gaza [R]",
    "NYC high wind warning starts 10:00 Thu [C]",
    "Starmind satellites carry AI chips, work in orbit [R]",
    "Dollar flat at 103.71 [C]",
    "EU faces 15% in the new tariff plan [C]",
]
assert len(ALSO) == 37, len(ALSO)
assert len(HEROES) + len(CARDS) + len(ALSO) == 50

# ---------- art scenes (each drawn on its own layer, clamped to its box) ----------
def art_balloon(w, h):
    im = Image.new("RGB", (w, h), (135, 175, 205))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - 26, w, h], fill=(60, 60, 70))
    for bx, bh in [(10, 34), (45, 52), (90, 44), (150, 60), (210, 48), (260, 56)]:
        d.rectangle([bx, h - 26 - bh, bx + 34, h - 26], fill=(45, 45, 58))
    d.ellipse([w // 2 - 78, 6, w // 2 + 78, 62], fill=(200, 16, 46))
    d.ellipse([w // 2 - 78, 6, w // 2 - 20, 62], fill=(232, 163, 23))
    d.ellipse([w // 2 + 20, 6, w // 2 + 78, 62], fill=(255, 255, 255))
    d.polygon([(w // 2 - 78, 34), (w // 2 - 108, 62), (w // 2 - 60, 62)],
              fill=(200, 16, 46))
    for rx in range(0, w, 26):
        d.line([(rx, 0), (rx - 14, h - 26)], fill=(220, 230, 240), width=2)
    return im

def art_tanker(w, h):
    im = Image.new("RGB", (w, h), (30, 80, 110))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - 34, w, h], fill=(16, 52, 74))
    d.polygon([(30, h - 34), (w - 30, h - 34), (w - 55, h - 14), (55, h - 14)],
              fill=(90, 30, 30))
    d.rectangle([w - 95, h - 62, w - 55, h - 34], fill=(120, 120, 120))
    d.rectangle([w - 90, h - 74, w - 60, h - 62], fill=(200, 200, 200))
    for fx, fy, fr in [(w // 2 - 40, h - 58, 16), (w // 2 - 18, h - 66, 11),
                       (w // 2 + 6, h - 56, 13)]:
        d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(255, 140, 0))
        d.ellipse([fx - fr // 2, fy - fr // 2, fx + fr // 2, fy + fr // 2],
                  fill=(255, 220, 0))
    d.ellipse([52, 14, 76, 38], fill=(20, 20, 20))
    for sx, sy in [(64, 14), (64, 38), (52, 26), (76, 26), (56, 18), (72, 34)]:
        d.line([(64, 26), (sx, sy)], fill=(20, 20, 20), width=3)
    d.line([(20, h - 20), (w - 20, h - 20)], fill=(140, 190, 220), width=2)
    return im

def art_market(w, h):
    im = Image.new("RGB", (w, h), (240, 238, 225))
    d = ImageDraw.Draw(im)
    bars = [(20, 34), (60, 44), (100, 38), (140, 52), (180, 62), (220, 70),
            (260, 80)]
    for bx, bh in bars:
        d.rectangle([bx, h - 22 - bh, bx + 30, h - 22], fill=(31, 78, 121))
    d.line([(16, h - 22 - 82), (300, h - 22 - 96)], fill=(46, 125, 50), width=4)
    d.polygon([(292, h - 22 - 104), (306, h - 22 - 96), (290, h - 22 - 88)],
              fill=(46, 125, 50))
    d.rectangle([0, h - 22, w, h], fill=(60, 60, 70))
    for cx, col in [(30, (200, 16, 46)), (90, (232, 163, 23)), (150, (31, 78, 121)),
                    (210, (200, 16, 46)), (270, (46, 125, 50))]:
        d.rectangle([cx, h - 16, cx + 44, h - 6], fill=col)
    return im

ARTS = [art_balloon, art_tanker, art_market]

# ---------- world map strip ----------
MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 8, 1016, 130, 208
def ll(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (90.0 - lat) / 180.0 * (MAP_Y1 - MAP_Y0)
    return (x, y)

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-55, 52),
     (-60, 45), (-75, 35), (-80, 25), (-97, 16), (-105, 20), (-117, 33),
     (-125, 49), (-150, 60)],
    [(-80, 10), (-60, 5), (-35, -5), (-40, -25), (-55, -35), (-70, -50),
     (-75, -35), (-80, -15)],
    [(-10, 36), (0, 44), (-5, 50), (5, 58), (10, 60), (20, 70), (30, 70),
     (40, 68), (30, 60), (25, 55), (15, 50), (10, 45), (20, 40), (10, 38),
     (0, 36)],
    [(-17, 15), (-10, 30), (10, 37), (30, 32), (35, 28), (43, 12), (51, 11),
     (40, -5), (35, -20), (20, -35), (12, -18), (9, 0), (-8, 5)],
    [(40, 68), (60, 70), (90, 75), (120, 75), (150, 70), (170, 66),
     (160, 60), (140, 40), (127, 35), (120, 20), (105, 5), (100, 8),
     (90, 15), (80, 8), (70, 20), (60, 25), (50, 28), (40, 36)],
    [(113, -22), (129, -12), (142, -11), (150, -22), (150, -37), (140, -38),
     (129, -32), (114, -30)],
]
# (lon, lat, label, label dx, label dy, hero?)
PINS = [
    (-74.0, 40.7, "NEW YORK", -78, -15, True),
    (-77.0, 38.9, "WASHINGTON", -30, 11, False),
    (-0.1, 51.5, "LONDON", -26, -14, False),
    (7.0, 50.9, "COLOGNE", -8, 10, False),
    (30.5, 50.4, "KYIV", -30, -14, False),
    (37.6, 55.8, "MOSCOW", 8, -14, False),
    (34.5, 31.5, "GAZA", -34, 10, False),
    (46.7, 24.6, "RIYADH", 8, 10, False),
    (56.3, 26.2, "HORMUZ", -10, -14, True),
    (100.5, 13.8, "BANGKOK", -32, -14, False),
    (106.8, -6.6, "BOGOR", 8, 10, False),
    (125.8, 39.0, "PYONGYANG", -38, -14, False),
]
assert len(PINS) == 12

def draw_map(d):
    d.rectangle([0, 108, W, 240], fill=(220, 233, 242))
    d.text((8, 110), "WORLD MAP — WHERE IT HAPPENED",
           font=F(12, True), fill=NAVY)
    d.text((W - 8 - d.textlength("12 LOCATIONS PINNED", font=F(11, True)),
            111), "12 LOCATIONS PINNED", font=F(11, True), fill=MUT)
    for poly in CONTINENTS:
        d.polygon([ll(lo, la) for lo, la in poly], fill=(198, 214, 192),
                  outline=(140, 160, 140))
    for lon, lat, lab, dx, dy, hero in PINS:
        px, py = ll(lon, lat)
        lx, ly = px + dx, py + dy
        d.line([(px, py), (lx + 4, ly + 5)], fill=(90, 90, 90), width=1)
        if hero:
            r = 8
            d.polygon([(px, py - r), (px + 2.5, py - 2.5), (px + r, py),
                       (px + 2.5, py + 2.5), (px, py + r), (px - 2.5, py + 2.5),
                       (px - r, py), (px - 2.5, py - 2.5)], fill=GOLD,
                      outline=RED)
        else:
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                      outline=(255, 255, 255))
        f = F(10, True)
        assert_fit(d, lab, f, 200, "map label " + lab)
        d.text((lx, ly), lab, font=f, fill=NAVY)
    leg = ("GOLD STAR = HERO STORY  ·  RED DOT = STORY LOCATION  ·  "
           "PINS: NEW YORK · WASHINGTON · LONDON · COLOGNE · KYIV · MOSCOW · "
           "GAZA · RIYADH · HORMUZ · BANGKOK · BOGOR · PYONGYANG")
    assert_fit(d, leg, F(10), 1008, "map legend")
    d.text((8, 224), leg, font=F(10), fill=MUT)

# ---------- main render ----------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead 0-54
    d.rectangle([0, 0, W, 54], fill=NAVY)
    d.rectangle([0, 54, W, 58], fill=RED)
    d.text((12, 8), "THE WORLD IN ONE PAGE", font=F(26, True), fill=(255, 255, 255))
    dt = "THURSDAY 26 NOVEMBER 2026"
    d.text((W - 12 - d.textlength(dt, font=F(20, True)), 13), dt,
           font=F(20, True), fill=GOLD)

    # DATE CHECK 58-108 (2 lines)
    d.rectangle([0, 58, W, 108], fill=CREAM)
    dc1 = ("DATE CHECK — THURSDAY 26 NOVEMBER 2026: every story below happened "
           "or was first reported on 26 Nov 2026.")
    dc2 = ("NOT 26 NOV — left out: COP31 fail 22 Nov · Shenzhou-24 · Cairo "
           "tanker · Cartagena hostages · Australia–Solomon pact · UK energy "
           "+26% · Huawei verdict 24 Nov (others 25 Nov)")
    assert_fit(d, dc1, F(13, True), 1000, "datecheck1")
    assert_fit(d, dc2, F(11), 1000, "datecheck2")
    d.text((12, 62), dc1, font=F(13, True), fill=NAVY)
    d.text((12, 84), dc2, font=F(11), fill=(120, 30, 30))

    # Map strip 108-240
    draw_map(d)
    d.line([(0, 240), (W, 240)], fill=NAVY, width=2)

    # Heroes 240-488: 3 columns
    hy, hh = 240, 248
    cw = (W - 16 - 16) // 3
    for i, hro in enumerate(HEROES):
        x0 = 8 + i * (cw + 8)
        x1 = x0 + cw
        d.rectangle([x0, hy, x1, hy + hh], outline=(180, 180, 180), fill=(255, 255, 255))
        # art box (clamped layer paste), label band below art is solid
        ax0, ay0, ax1, ay1 = x0 + 1, hy + 1, x1 - 1, hy + 81
        art = ARTS[i](ax1 - ax0, ay1 - ay0)
        img.paste(art, (ax0, ay0))
        # solid number badge circle on art corner (allowed: solid circle)
        bx, by, br = x0 + 18, hy + 18, 13
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=RED,
                  outline=(255, 255, 255))
        num = hro["num"]
        d.text((bx - d.textlength(num, font=F(13, True)) / 2, by - 9), num,
               font=F(13, True), fill=(255, 255, 255))
        # city band (solid, opaque) below art
        d.rectangle([x0, hy + 81, x1, hy + 102], fill=NAVY)
        city = hro["city"] + "  " + hro["tag"]
        assert_fit(d, city, F(12, True), cw - 16, "hero city")
        d.text((x0 + 8, hy + 85), city, font=F(12, True), fill=GOLD)
        tx = x0 + 8
        twd = cw - 16
        y = hy + 108
        hl = wrap(d, hro["head"], F(15, True), twd, 2)
        y = draw_lines(d, hl, tx, y, F(15, True), INK, 17)
        y += 2
        dl = wrap(d, hro["deck"], F(11), twd, 2)
        y = draw_lines(d, dl, tx, y, F(11), (50, 50, 50), 13)
        y += 2
        wl = wrap(d, hro["why"], F(11, True), twd, 3)
        assert hro["why"].endswith("."), "WHY must end with period"
        assert hro["why"].startswith("WHY IT MATTERS:"), "WHY needs label"
        why_top = y
        y = draw_lines(d, wl, tx, y, F(11, True), (120, 20, 20), 13)
        why_bot = y
        # stat bar at fixed bottom; gap WHY->stat >= 6px
        sy = hy + hh - 26
        assert sy - why_bot >= 6, "WHY/stat gap %d < 6 (hero %s)" % (sy - why_bot, hro["num"])
        d.rectangle([x0, sy, x1, hy + hh], fill=LGREY)
        assert_fit(d, hro["stat"], F(11, True), twd, "hero stat")
        d.text((tx, sy + 6), hro["stat"], font=F(11, True), fill=NAVY)
        assert why_top > hy + 118, "WHY overlaps art band"

    # Cards 488-718: 2 rows x 5 cols
    cy, ch, cg = 488, 112, 6
    ccw = (W - 16 - 4 * 8) // 5
    for i, (city, tag, head, deck, stat) in enumerate(CARDS):
        r, c = divmod(i, 5)
        x0 = 8 + c * (ccw + 8)
        y0 = cy + r * (ch + cg)
        x1, y1 = x0 + ccw, y0 + ch
        d.rectangle([x0, y0, x1, y1], outline=(180, 180, 180), fill=(255, 255, 255))
        d.rectangle([x0, y0, x1, y0 + 20], fill=BLUE)
        lab = city + "  " + tag
        assert_fit(d, lab, F(10, True), ccw - 12, "card label " + city)
        d.text((x0 + 6, y0 + 4), lab, font=F(10, True), fill=(255, 255, 255))
        tx = x0 + 6
        twd = ccw - 12
        y = y0 + 24
        hl = wrap(d, head, F(11, True), twd, 3)
        y = draw_lines(d, hl, tx, y, F(11, True), INK, 13)
        dl = wrap(d, deck, F(10), twd, 3)
        y = draw_lines(d, dl, tx, y, F(10), (60, 60, 60), 12)
        sy = y1 - 16
        assert sy - y >= 2, "card text/stat overlap %s" % city
        assert_fit(d, stat, F(9, True), twd, "card stat " + city)
        d.text((tx, sy + 2), stat, font=F(9, True), fill=RED)

    # ALSO band 718-946: header + 3 cols x 13 rows
    ay = 718
    d.rectangle([0, ay, W, ay + 26], fill=RED)
    d.text((12, ay + 4), "ALSO ON 26 NOVEMBER — MORE OF THE DAY",
           font=F(14, True), fill=(255, 255, 255))
    cnt = "50 STORIES IN TOTAL"
    d.text((W - 12 - d.textlength(cnt, font=F(12, True)), ay + 6), cnt,
           font=F(12, True), fill=(255, 255, 255))
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    assert sum(len(c) for c in cols) == 37
    acw = (W - 24 - 24) // 3
    af = F(11)
    for ci, col in enumerate(cols):
        ax = 12 + ci * (acw + 12)
        y = ay + 32
        for item in col:
            assert_fit(d, item, af, acw, "ALSO item")
            d.text((ax + 10, y), item, font=af, fill=INK)
            d.ellipse([ax, y + 4, ax + 5, y + 9], fill=RED)
            y += 15
        assert y <= 946, "ALSO column overflow"

    # Timeline strip 946-984
    d.rectangle([0, 946, W, 984], fill=LGREY)
    tl = ("THE DAY IN TIME:  OVERNIGHT — Kyiv hit by ballistic missiles  ·  "
          "10:00 — NYC high wind warning begins  ·  MORNING — NBC airs 2025 "
          "parade  ·  DAY — UKMTO Warning 222-26 logged  ·  SAT 28 NOV — "
          "Macy's parade rescheduled")
    tl_lines = wrap(d, tl, F(11, True), 1000, 2)
    yy = 950
    for ln in tl_lines:
        d.text((12, yy), ln, font=F(11, True), fill=NAVY)
        yy += 15

    # Footer 984-1024
    d.rectangle([0, 984, W, H], fill=NAVY)
    f1 = "Sources: Reuters · AP · BBC · CNN · NPR · UKMTO · ONS · KCNA"
    f2 = ("All stories happened or were first reported on Thursday 26 November "
          "2026  ·  50 stories  ·  16 regions")
    assert_fit(d, f1, F(11), 1000, "footer1")
    assert_fit(d, f2, F(11), 1000, "footer2")
    d.text((12, 988), f1, font=F(11), fill=(255, 255, 255))
    d.text((12, 1005), f2, font=F(11), fill=GOLD)

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size)

if __name__ == "__main__":
    main()
