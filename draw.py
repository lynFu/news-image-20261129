"""Draw the 29 November 2026 front page: one 1024x1024 flat editorial image.

Everything is drawn from scratch with Pillow primitives: solid paper
background, line icons, serif headlines and sans body text. No photo, no
network, no randomness, so repeated runs produce identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
CARD = (255, 255, 255)
INK = (26, 26, 26)
GREY = (90, 86, 78)
RED = (179, 39, 30)
NAVY = (31, 58, 95)
TEAL = (15, 106, 96)
GOLD = (176, 124, 22)
PURPLE = (94, 63, 138)
TINTS = [(253, 232, 229), (226, 234, 245), (222, 240, 236), (250, 238, 210),
         (236, 230, 245)]

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, lines, fnt, fill, leading):
    """Draw lines top-down; return the y just below the last line."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def circle_icon(draw, cx, cy, r, tint, colour, kind):
    """A flat tinted disc with a simple line icon drawn inside it."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tint,
                 outline=colour, width=3)
    s = 5  # stroke
    if kind == "ballot":
        # ballot box: box, lid, slot and a tick above it
        draw.rectangle([cx - 26, cy - 6, cx + 26, cy + 26], outline=colour,
                       width=s)
        draw.line([cx - 32, cy - 6, cx + 32, cy - 6], fill=colour, width=s)
        draw.line([cx - 12, cy - 6, cx + 12, cy - 6], fill=PAPER, width=s)
        draw.line([cx - 16, cy + 6, cx - 4, cy + 18, cx + 18, cy - 12],
                  fill=colour, width=s)
    elif kind == "talks":
        # two heads in discussion, with speech ticks beneath
        draw.ellipse([cx - 30, cy - 26, cx - 6, cy - 2], outline=colour,
                     width=s)
        draw.ellipse([cx + 6, cy - 26, cx + 30, cy - 2], outline=colour,
                     width=s)
        draw.arc([cx - 34, cy - 2, cx - 2, cy + 28], 180, 360, fill=colour,
                 width=s)
        draw.arc([cx + 2, cy - 2, cx + 34, cy + 28], 180, 360, fill=colour,
                 width=s)
    elif kind == "shield":
        # shield outline with a diagonal missile crossing it
        pts = [(cx, cy - 30), (cx + 26, cy - 20), (cx + 26, cy + 4),
               (cx, cy + 30), (cx - 26, cy + 4), (cx - 26, cy - 20)]
        draw.polygon(pts, outline=colour, width=s)
        draw.line([cx - 22, cy + 22, cx + 22, cy - 22], fill=colour, width=s)
        draw.line([cx + 14, cy - 26, cx + 28, cy - 26], fill=colour, width=s)
        draw.line([cx + 21, cy - 26, cx + 21, cy - 12], fill=colour, width=s)
    elif kind == "film":
        # film camera: body, lens and two reels
        draw.rectangle([cx - 32, cy - 18, cx + 32, cy + 20], outline=colour,
                       width=s)
        draw.ellipse([cx - 12, cy - 8, cx + 12, cy + 16], outline=colour,
                     width=s)
        draw.ellipse([cx - 30, cy - 28, cx - 12, cy - 10], outline=colour,
                     width=s)
        draw.ellipse([cx + 12, cy - 28, cx + 30, cy - 10], outline=colour,
                     width=s)
    elif kind == "pin":
        # map pin with a tick: a local vote somewhere in the country
        draw.ellipse([cx - 20, cy - 28, cx + 20, cy + 12], outline=colour,
                     width=s)
        draw.polygon([(cx - 14, cy + 6), (cx + 14, cy + 6), (cx, cy + 30)],
                     outline=colour, width=s)
        draw.line([cx - 9, cy - 8, cx - 2, cy - 1, cx + 10, cy - 14],
                  fill=colour, width=s)


STORIES = [
    dict(kicker="SPAIN  •  ELECTION", colour=RED, tint=0, icon="ballot",
         headline="Spain votes in snap general election",
         fact=("Final polls put the conservative People's Party first; to "
               "govern it would likely need far-right Vox — a first since "
               "Franco."),
         source="Sources: Al Jazeera, Reuters",
         detail="350 Congress seats • Polls close 8pm"),
    dict(kicker="ISRAEL  •  COALITION TALKS", colour=NAVY, tint=1,
         icon="talks",
         headline="Netanyahu meets Eisenkot on unity deal",
         fact=("The PM offered a rotation unity government, with rival "
               "Gadi Eisenkot serving as prime minister first."),
         source="Sources: Reuters, The Hindu"),
    dict(kicker="SAUDI ARABIA  •  DEFENCE", colour=TEAL, tint=2,
         icon="shield",
         headline="Saudi defences stop missile aimed at Riyadh",
         fact=("A Houthi ballistic missile was intercepted after 2:30am "
               "alerts; missiles at Al-Ahsa and Abqaiq were stopped too."),
         source="Sources: Arab News, Gulf News"),
    dict(kicker="BRITAIN  •  ROYAL FILM", colour=GOLD, tint=3, icon="film",
         headline="Princess Kate's “Heal” film premieres on BBC One",
         fact=("Her film on cancer and recovery follows her Three Peaks "
               "Challenge for the Royal Marsden Cancer Charity."),
         source="Sources: USA Today, The Times"),
    dict(kicker="ECUADOR  •  ELECTIONS", colour=PURPLE, tint=4, icon="pin",
         headline="Ecuador votes in local elections",
         fact=("13m+ voters pick 5,749 local officials; the vote was moved "
               "up to dodge the El Niño peak."),
         source="Sources: Al Jazeera, AP"),
]


def build_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36                      # side margin
    cw = W - 2 * mx              # content width

    # ---- masthead ----
    f_kick = font(SANS_BOLD, 21)
    f_title = font(SERIF, 60)
    f_date = font(SANS_BOLD, 32)
    f_sub = font(SANS, 21)
    d.text((mx, 22), "THE WORLD IN ONE PICTURE", font=f_kick, fill=RED)
    d.text((mx, 46), "The Day in the World", font=f_title, fill=INK)
    d.text((mx, 118), "SUNDAY, 29 NOVEMBER 2026", font=f_date, fill=NAVY)
    d.text((mx, 156), "Five stories from around the world — Sunday's news "
           "in one page", font=f_sub, fill=GREY)
    d.rectangle([mx, 186, mx + cw, 190], fill=INK)
    d.rectangle([mx, 194, mx + cw, 200], fill=RED)

    # ---- hero story: Spain ----
    hero = STORIES[0]
    hy0, hy1 = 210, 452
    d.rectangle([mx, hy0, mx + cw, hy1], fill=CARD, outline=INK, width=2)
    d.rectangle([mx, hy0, mx + 10, hy1], fill=RED)
    circle_icon(d, mx + 78, hy0 + 110, 54, TINTS[0], RED, "ballot")
    tx = mx + 158
    tw = mx + cw - 16 - tx
    y = hy0 + 18
    y = para(d, tx, y, [hero["kicker"]], font(SANS_BOLD, 20), RED, 26)
    y = para(d, tx, y + 4,
             wrap(d, hero["headline"], font(SERIF, 38), tw),
             font(SERIF, 38), INK, 46)
    y = para(d, tx, y + 8,
             wrap(d, hero["fact"], font(SANS, 22), tw),
             font(SANS, 22), INK, 29)
    y = para(d, tx, y + 10, [hero["detail"] + "  •  " + hero["source"]],
             font(SANS_BOLD, 18), GREY, 24)

    # ---- four stories in a 2 x 2 grid ----
    # Each cell: icon + kicker on the top row, headline and fact below
    # them at full cell width, source line pinned to the bottom edge.
    gap = 16
    cell_w = (cw - gap) // 2
    cell_h = 240
    gy0 = 468
    for i, st in enumerate(STORIES[1:]):
        row, col = divmod(i, 2)
        x0 = mx + col * (cell_w + gap)
        y0 = gy0 + row * (cell_h + gap)
        x1, y1 = x0 + cell_w, y0 + cell_h
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=INK, width=2)
        d.rectangle([x0, y0, x1, y0 + 6], fill=st["colour"])
        circle_icon(d, x0 + 46, y0 + 46, 30, TINTS[st["tint"]],
                    st["colour"], st["icon"])
        yy = y0 + 30
        yy = para(d, x0 + 84, yy, [st["kicker"]], font(SANS_BOLD, 16),
                  st["colour"], 21)
        yy = para(d, x0 + 18, y0 + 82,
                  wrap(d, st["headline"], font(SERIF, 25), cell_w - 36),
                  font(SERIF, 25), INK, 30)
        yy = para(d, x0 + 18, y0 + 148,
                  wrap(d, st["fact"], font(SANS, 18), cell_w - 36),
                  font(SANS, 18), INK, 22)
        d.text((x0 + 18, y1 - 24), st["source"], font=font(SANS_BOLD, 15),
               fill=GREY)

    # ---- footer ----
    d.text((mx, 976),
           "All five stories happened or were first reported on "
           "Sunday, 29 November 2026.",
           font=font(SANS, 18), fill=GREY)
    return img
