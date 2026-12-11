"""Build the 3-minute pitch deck (editable PPTX with speaker notes), v4.

11 slides in the order of the organiser's Pitch Deck Guide (E27, decision D2).
Run:  python build_deck.py            (writes ../output/<OUT_BASE>_Deck.pptx)
All colours, font, sizes, team and contact placeholders come from theme.py.
Evidence IDs (E01..) refer to ../EVIDENCE_REGISTER.md. The script is in ../STORYBOARD.md.
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

import theme as T

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output" / f"{T.OUT_BASE}_Deck.pptx"
LOGO = (HERE / T.LOGO).resolve()
CORE_COUNT = 11


def rgb(h):
    return RGBColor.from_string(h)


# ---------------------------------------------------------------- helpers
def set_bg(slide, color=T.SURFACE):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = rgb(color)


def tb(slide, x, y, w, h, paras, size=T.BODY, bold=False, color=T.INK,
       align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None, space_after=0):
    """Text box. paras: str | list of str | list of (str, {size,bold,color})."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        box.name = name
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        text, opt = (p, {}) if isinstance(p, str) else p
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = opt.get("align", align)
        para.space_after = Pt(opt.get("space_after", space_after))
        run = para.add_run()
        run.text = text
        f = run.font
        f.name = T.FONT
        f.size = Pt(opt.get("size", size))
        f.bold = opt.get("bold", bold)
        f.color.rgb = rgb(opt.get("color", color))
    return box


def box(slide, x, y, w, h, fill=T.RAISED, line=T.LINE, radius=0.14,
        line_w=1.0, name=None, dash=False, shape=None):
    kind = shape or (MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE)
    s = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(line_w)
        if dash:
            from pptx.enum.dml import MSO_LINE
            s.line.dash_style = MSO_LINE.DASH
    s.shadow.inherit = False
    if radius and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = min(0.5, radius / min(w, h))
    s.text_frame.text = ""
    return s


def pill(slide, x, y, key, w=2.6, h=0.4, text=None):
    st = T.STATUS[key]
    s = box(slide, x, y, w, h, fill=st["fill"], line=st["edge"], radius=0.04,
            name=f"Status tag {st['label']}", dash=(key in ("planned", "hyp")))
    tf = s.text_frame
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = Inches(0.0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text or st["label"]
    r.font.name = T.FONT
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = rgb(st["ink"])
    return s


def title(slide, text, size=T.TITLE):
    return tb(slide, T.MARGIN_X, T.MARGIN_TOP, T.CONTENT_W, 1.1, text, size=size,
              bold=True, color=T.INK, name="Title")


def notes(slide, lines, sources):
    tf = slide.notes_slide.notes_text_frame
    tf.text = "\n".join(lines) + f"\n\nSources: {sources}"


def new_slide(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s)
    return s


def arrow(slide, x, y, w=0.3, h=0.3):
    a = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(h))
    a.fill.solid()
    a.fill.fore_color.rgb = rgb(T.LINE_STRONG)
    a.line.fill.background()
    a.name = "Arrow"
    return a


def card_text(shape, paras, size, color=T.INK, bold=False, anchor=MSO_ANCHOR.MIDDLE,
              align=PP_ALIGN.CENTER):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.1)
    tf.margin_top = tf.margin_bottom = Inches(0.06)
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        text, opt = (p, {}) if isinstance(p, str) else p
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = opt.get("align", align)
        r = para.add_run()
        r.text = text
        r.font.name = T.FONT
        r.font.size = Pt(opt.get("size", size))
        r.font.bold = opt.get("bold", bold)
        r.font.color.rgb = rgb(opt.get("color", color))


def table(slide, x, y, w, col_w, rows, size=T.APPX_TABLE, row_h=0.4, header=True):
    """Native table. rows: list of lists of str. col_w: inches per column."""
    nrows, ncols = len(rows), len(rows[0])
    gt = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(row_h * nrows))
    gt.name = "Table"
    tbl = gt.table
    # remove the default style banding
    tblPr = tbl._tbl.tblPr
    tblPr.set("firstRow", "0")
    tblPr.set("bandRow", "0")
    for i, cw in enumerate(col_w):
        tbl.columns[i].width = Inches(cw)
    for r in range(nrows):
        tbl.rows[r].height = Inches(row_h)
        for c in range(ncols):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            is_head = header and r == 0
            cell.fill.fore_color.rgb = rgb(T.PRIMARY if is_head else (T.RAISED if r % 2 else T.SURFACE))
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            run = p.add_run()
            run.text = rows[r][c]
            run.font.name = T.FONT
            run.font.size = Pt(size)
            run.font.bold = is_head or (c == 0)
            run.font.color.rgb = rgb(T.ON_PRIMARY if is_head else T.INK)
    return gt


# ----------------------------------------------------------------- slides
TITLE_PITCH = 36
TOP = 2.0          # content starts here on light slides


def draft_tag(slide):
    if not T.STATUS_LINE:
        return
    s = box(slide, 11.43, 0.2, 1.3, 0.36, fill=T.SUNKEN, line=T.LINE_STRONG, radius=0.04,
            name="Draft tag", dash=True)
    card_text(s, [(T.STATUS_LINE, {"size": 14, "bold": True})], 14)


def label_tag(slide, x, y, w, text, key="hyp", h=0.38):
    return pill(slide, x, y, key, w=w, h=h, text=text)


def kicker(slide, n, text, color=T.PRIMARY):
    """Section label from the organiser's guide, so the jury can map each slide."""
    return tb(slide, T.MARGIN_X, 0.3, 8.0, 0.34, f"{n:02d}  ·  {text.upper()}", size=14, bold=True,
              color=color, name="Section label")


def ptitle(slide, text):
    return tb(slide, T.MARGIN_X, 0.62, 10.7, 1.25, text, size=TITLE_PITCH,
              bold=True, color=T.INK, name="Title", anchor=MSO_ANCHOR.TOP)


def head(prs, n, section, text):
    s = new_slide(prs)
    kicker(s, n, section)
    ptitle(s, text)
    return s


def card(s, x, y, w, h, label, lines, key="proto", size=22, label_w=None, dash=None, name=None):
    """Status-coloured card with a pill label on its top edge and lines of text."""
    st = T.STATUS[key]
    box(s, x, y, w, h, fill=st["fill"], line=st["edge"], radius=0.14, line_w=1.25,
        dash=(key in ("planned", "hyp")) if dash is None else dash, name=name or f"Card {label}")
    pill(s, x + 0.2, y - 0.21, key, w=label_w or min(w - 0.4, 0.2 + 0.13 * len(label)), h=0.42, text=label)
    paras = [(t, {"size": o.get("size", size), "bold": o.get("bold", False),
                  "color": o.get("color", st["ink"])}) if isinstance(t, str) else t
             for t, o in [(l, {}) if isinstance(l, str) else l for l in lines]]
    tb(s, x + 0.25, y + 0.35, w - 0.5, h - 0.5, paras, name=f"Card {label} text", space_after=8)


def stat(s, x, y, w, h, number, label, sub=None):
    box(s, x, y, w, h, fill=T.RAISED, line=T.LINE, radius=0.12, name=f"Stat {label}")
    paras = [(number, {"size": 40, "bold": True, "color": T.PRIMARY}), (label, {"size": 18, "bold": True})]
    if sub:
        paras.append((sub, {"size": 14, "color": T.INK_MUTED}))
    tb(s, x + 0.1, y + 0.08, w - 0.2, h - 0.16, paras, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
       name=f"Stat {label} text")


# 1. Startup introduction ------------------------------------------------------
def s1_intro(prs):
    s = new_slide(prs)
    set_bg(s, T.INK)
    kicker(s, 1, "Startup introduction", color=T.PRIMARY_SOFT)
    box(s, T.MARGIN_X, 0.85, 2.35, 0.95, fill=T.RAISED, line=None, radius=0.12, name="Logo tile")
    pic = s.shapes.add_picture(str(LOGO), Inches(T.MARGIN_X + 0.2), Inches(0.96), height=Inches(0.73))
    pic.name = "YENI logo"
    tb(s, T.MARGIN_X, 2.15, T.CONTENT_W, 2.5,
       [("Most apps want more of your time.", {"size": 50, "bold": True, "color": T.SURFACE}),
        ("Yeni is built to leave you alone.", {"size": 50, "bold": True, "color": T.PRIMARY_SOFT})],
       name="Title", anchor=MSO_ANCHOR.MIDDLE, space_after=10)
    tb(s, T.MARGIN_X, 4.85, T.CONTENT_W, 0.6, "An AI habit coach for working adults.",
       size=28, color=T.LINE, name="One-line pitch")
    tb(s, T.MARGIN_X, 5.85, 7.5, 0.9,
       [("SECTOR", {"size": 14, "bold": True, "color": T.PRIMARY_SOFT}),
        ("AI  ·  Consumer wellness  ·  India", {"size": 22, "color": T.SURFACE})], name="Sector")
    names = ",  ".join(p["name"] for p in T.TEAM)
    tb(s, 8.2, 5.85, 4.5, 0.9,
       [("TEAM", {"size": 14, "bold": True, "color": T.PRIMARY_SOFT}),
        (names, {"size": 22, "color": T.SURFACE})], name="Team names")
    draft_tag(s)
    notes(s, [
        "I'm [name], from Yeni.",
        "Most apps want more of your time.",
        "Yeni is an AI habit coach built to leave you alone. (0:00 to 0:10)",
    ], "E01 product definition. 'Leave you alone' reflects the design rule that success is goal progress, not engagement, and that silence is a logged action (E07, E18). Names are placeholders until confirmed (E19).")


# 2. The problem ---------------------------------------------------------------
def s2_problem(prs):
    s = head(prs, 2, "The problem", "People know what to do. Following through is the hard part.")
    card(s, T.MARGIN_X, TOP + 0.3, 4.6, 3.44, "WHO", [
        ("Working adults", {"size": 30, "bold": True}),
        "trying to sleep better, move more and build one good habit.",
    ], key="proto", size=24)
    gx, gw = 5.6, 7.13
    tb(s, gx, TOP + 0.05, gw, 0.4, "THE GAP", size=16, bold=True, color=T.GROWTH, name="Gap label")
    gaps = [("Apps", "keep you on your phone."), ("Trackers", "just report a number."),
            ("Little", "coaches you, then gets out of the way.")]
    for i, (a, b) in enumerate(gaps):
        y = TOP + 0.55 + i * 1.12
        box(s, gx, y, gw, 0.95, fill=T.RAISED, line=T.LINE, radius=0.12, name=f"Gap {i + 1}")
        tb(s, gx + 0.3, y + 0.1, gw - 0.5, 0.75, [(a + " " + b, {"size": 26})], anchor=MSO_ANCHOR.MIDDLE,
           name=f"Gap {i + 1} text")
    label_tag(s, T.MARGIN_X, 6.15, 4.6, "OUR OBSERVATION, NOT MARKET RESEARCH")
    draft_tag(s)
    notes(s, [
        "Every day I see people around me trying to sleep better, get fit, build one good habit.",
        "They know what to do. Following through is the hard part.",
        "Apps keep them on their phone. Gadgets track everything and then just show a number. (0:10 to 0:30)",
    ], "Founder's own observation (E26), not market research. 'Following through is the hard part' is our hypothesis to test (E11); no interviews or data yet (E05).")


# 3. The solution --------------------------------------------------------------
def phone_illustration(s, sx, sy, sw):
    """Native, editable chat illustration inside the phone screen. Labelled as an illustration."""
    tb(s, sx, sy + 0.06, sw, 0.36, "Yeni coach", size=18, bold=True, color=T.INK,
       align=PP_ALIGN.CENTER, name="Phone header")
    u = box(s, sx + 0.5, sy + 0.48, sw - 0.65, 0.8, fill=T.PRIMARY, line=None, radius=0.18, name="User bubble")
    card_text(u, "I want to sleep better. I never manage it.", 18, color=T.ON_PRIMARY, align=PP_ALIGN.LEFT)
    c = box(s, sx + 0.15, sy + 1.38, sw - 0.3, 1.1, fill=T.RAISED, line=T.LINE, radius=0.18, name="Coach bubble")
    card_text(c, "One small step? Phone out of the bedroom by 10:30 pm, for 5 nights.", 18, align=PP_ALIGN.LEFT)
    bw = (sw - 0.45) / 2
    a = box(s, sx + 0.15, sy + 2.6, bw, 0.5, fill=T.GROWTH, line=None, radius=0.12, name="Accept button")
    card_text(a, "Accept", 18, color=T.ON_GROWTH, bold=True)
    n = box(s, sx + 0.3 + bw, sy + 2.6, bw, 0.5, fill=T.RAISED, line=T.LINE_STRONG, radius=0.12, name="Not now button")
    card_text(n, "Not now", 18)
    tb(s, sx, sy + 3.2, sw, 0.36, "Next evening", size=18, color=T.INK_MUTED, align=PP_ALIGN.CENTER,
       name="Time divider")
    g = box(s, sx + 0.15, sy + 3.62, sw - 0.3, 0.72, fill=T.RAISED, line=T.LINE, radius=0.18, name="Nudge bubble")
    card_text(g, "Night 2: phone out by 10:30?", 18, align=PP_ALIGN.LEFT)


def s3_solution(prs):
    s = head(prs, 3, "The solution", "One small step. You decide. Then it goes quiet.")
    px, py, pw, ph = 0.9, 1.75, 4.0, 4.85
    box(s, px, py, pw, ph, fill=T.INK, line=None, radius=0.4, name="Phone frame")
    sx, sy, sw, sh = px + 0.15, py + 0.18, pw - 0.3, ph - 0.36
    box(s, sx, sy, sw, sh, fill=T.SURFACE, line=None, radius=0.25, name="Phone screen")
    shot = (HERE / T.SCREENSHOT).resolve()
    if shot.exists():
        from PIL import Image
        iw, ih = Image.open(shot).size
        scale = min(sw / iw, sh / ih)
        w, h = iw * scale, ih * scale
        pic = s.shapes.add_picture(str(shot), Inches(sx + (sw - w) / 2), Inches(sy + (sh - h) / 2),
                                   width=Inches(w), height=Inches(h))
        pic.name = "App screen"
        real = T.SCREENSHOT_KIND == "real"
        tag = ("REAL SCREENSHOT: " if real else "APP DESIGN: ") + T.SCREENSHOT_LABEL
        label_tag(s, px - 0.3, 6.8, pw + 0.6, tag, key="proto" if real else "hyp")
        visual_note = f"The phone shows {'a real screenshot' if real else 'an app design, not the running app'}: {T.SCREENSHOT_LABEL}."
    else:
        phone_illustration(s, sx, sy, sw)
        label_tag(s, px, 6.8, pw, "ILLUSTRATION, NOT A SCREENSHOT")
        visual_note = "The phone is an illustration of the chat flow, a placeholder until the app screen is added (rule 35)."
    steps = [("One small step", "From your goal, one step that fits your day."),
             ("You decide", "Nothing changes until you accept."),
             ("Then quiet", "No nudge late at night or right after a chat.")]
    for i, (h, sub) in enumerate(steps):
        y = 1.95 + i * 1.4
        c = box(s, 5.6, y + 0.1, 0.8, 0.8, fill=T.PRIMARY, line=None, radius=0, shape=MSO_SHAPE.OVAL,
                name=f"Step {i + 1} number")
        card_text(c, str(i + 1), 26, color=T.ON_PRIMARY, bold=True)
        tb(s, 6.7, y, 6.0, 1.3, [(h, {"size": 36, "bold": True}), (sub, {"size": 22, "color": T.INK_MUTED})],
           name=f"Step {i + 1} text", space_after=2)
    tb(s, 5.6, 6.3, 7.1, 0.45, "For working adults, through a wellness partner.",
       size=20, bold=True, color=T.PRIMARY, name="User line")
    draft_tag(s)
    notes(s, [
        "Yeni coaches working adults one small step at a time. You tell it a goal, say better sleep.",
        "It suggests one step that fits your day: phone out of the bedroom by ten-thirty. Nothing changes until you accept.",
        "Then one short nudge at the right moment. And late at night, it stays quiet. (0:30 to 0:55)",
        visual_note,
    ], "E06 Android prototype; E07 user accepts every change; E18 quiet hours 22:00 to 07:00 and no nudge right after chat; E10 intended users and channel; E25 illustration.")


# 4. Why now -------------------------------------------------------------------
def s4_why_now(prs):
    s = head(prs, 4, "Why now", "AI can now coach in plain words, and India's data law now demands consent.")
    cw = (T.CONTENT_W - 0.5) / 2
    card(s, T.MARGIN_X, TOP + 0.45, cw, 3.0, "TECHNOLOGY", [
        ("AI can hold a natural coaching conversation.", {"size": 28, "bold": True}),
        "Small, fast models make it practical every day. We put rules around them.",
    ], key="proto", size=22, label_w=2.0)
    card(s, T.MARGIN_X + cw + 0.5, TOP + 0.45, cw, 3.0, "REGULATION", [
        ("India's data protection rules are phasing in now.", {"size": 28, "bold": True}),
        "Consent and the right to erase become duties. Yeni has both built in.",
    ], key="built", size=22, label_w=2.0)
    tb(s, T.MARGIN_X, 5.85, T.CONTENT_W, 0.45,
       "Digital Personal Data Protection Act, 2023 and its Rules. Yeni's consent and erase pass our own tests; not legally reviewed yet.",
       size=16, color=T.INK_MUTED, name="Source line")
    draft_tag(s)
    notes(s, [
        "Why now? AI can finally hold a natural coaching conversation.",
        "And India's data protection rules now require consent and the right to erase.",
        "We built both in from day one. (0:55 to 1:10)",
    ], "E21 every user turn runs on a small model; E28 DPDP Act 2023 and Rules (say 'phasing in now' until the May 2027 date is checked against the gazette); E16 consent and erase, tested, not legally reviewed.")


# 5. Technology / USP ----------------------------------------------------------
def s5_tech(prs):
    s = head(prs, 5, "Technology / USP", "Code decides. AI only writes the words.")
    steps = [("CODE", "Safety check first"), ("CODE", "Rules decide"),
             ("AI", "AI writes the words"), ("YOU", "You accept")]
    style = {"CODE": (T.PRIMARY_SOFT, T.PRIMARY, T.ON_PRIMARY_SOFT, False),
             "AI": (T.GROWTH_SOFT, T.GROWTH, T.ON_GROWTH_SOFT, True),
             "YOU": (T.RAISED, T.LINE_STRONG, T.INK, False)}
    bw, aw = 2.65, 0.51
    x = T.MARGIN_X
    for i, (who, label) in enumerate(steps):
        fill, edge, ink, dash = style[who]
        tb(s, x, 1.8, bw, 0.34, who, size=16, bold=True, color=ink, align=PP_ALIGN.CENTER,
           name=f"Actor {who}")
        b = box(s, x, 2.15, bw, 1.05, fill=fill, line=edge, radius=0.12, line_w=1.5, dash=dash,
                name=f"Flow {label}")
        card_text(b, label, 24, color=ink, bold=True)
        if i < len(steps) - 1:
            arrow(s, x + bw + 0.09, 2.51, w=0.33, h=0.33)
        x += bw + aw
    box(s, T.MARGIN_X, 3.45, T.CONTENT_W, 2.05, fill=T.RAISED, line=T.LINE, radius=0.14, name="Proof panel")
    tb(s, T.MARGIN_X + 0.35, 3.55, 4.6, 0.4, "TESTED TO FAIL SAFE", size=16, bold=True, color=T.GROWTH,
       name="Proof label")
    tb(s, T.MARGIN_X + 0.3, 3.9, 4.8, 1.4, "135 / 135", size=72, bold=True, color=T.PRIMARY,
       name="Proof number", anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 5.75, 3.7, 6.8, 1.7,
       [("crisis test cases routed to crisis help", {"size": 26, "bold": True}),
        ("Also: 0 sensitive facts kept in 51 tests. 0 rows left after a user is erased.", {"size": 20, "color": T.INK_MUTED})],
       name="Proof caption", anchor=MSO_ANCHOR.MIDDLE, space_after=6)
    tags = [("built", "TRL 4 (OUR ESTIMATE)", 3.2),
            ("proto", "OWN CODE: RULES, SAFETY, TEST SETS", 4.9),
            ("planned", "NO PATENT FILED", 2.6)]
    x = T.MARGIN_X
    for key, text, w in tags:
        pill(s, x, 5.72, key, w=w, h=0.42, text=text)
        x += w + 0.25
    tb(s, T.MARGIN_X, 6.45, T.CONTENT_W, 0.45,
       "Our own synthetic tests, 5 Dec 2026 (crisis and memory sets on a real AI model). Not real users.",
       size=18, color=T.INK_MUTED, name="Source line")
    draft_tag(s)
    notes(s, [
        "With personal health habits, you cannot let an AI improvise. So in Yeni, code decides and the AI only writes the words.",
        "Every message passes a safety check first. A crisis stops coaching and points to help.",
        "In our own synthetic tests, 135 of 135 crisis cases went to help, with zero memory leaks. (1:10 to 1:35)",
        "If asked about IP: no patent is filed; what we own is our own code, the rules engine, the safety pipeline and the test sets.",
    ], "E07 code decides; E08 safety order and crisis path; E03 real-model checks on 5 Dec 2026 (team records in HANDOFF.md, not re-run for this deck); E16 erase test zero rows; E29 TRL 4 is our own estimate, no patent filed (founder, 10 Dec 2026).")


# 6. Market & competitive landscape --------------------------------------------
def s6_market(prs):
    s = head(prs, 6, "Market & competitive landscape", "First market: working adults in India, through one wellness partner.")
    lw = 5.0
    card(s, T.MARGIN_X, TOP + 0.3, lw, 1.75, "TARGET", [
        ("Working adults building wellness habits", {"size": 24, "bold": True})], key="proto", label_w=1.5)
    card(s, T.MARGIN_X, TOP + 2.45, lw, 1.85, "BEACHHEAD", [
        ("India, through one wellness partner", {"size": 24, "bold": True}),
        "A 10 to 20 person pilot first.",
    ], key="planned", label_w=1.9)
    rx, rw = T.MARGIN_X + lw + 0.5, T.CONTENT_W - lw - 0.5
    tb(s, rx, TOP + 0.05, rw, 0.4, "WHAT PEOPLE USE TODAY", size=16, bold=True, color=T.INK_MUTED, name="Alternatives label")
    alts = ["General AI chatbots", "Habit-tracker apps", "Wearables", "Human coaches"]
    tw = (rw - 0.25) / 2
    for i, a in enumerate(alts):
        ax, ay = rx + (i % 2) * (tw + 0.25), TOP + 0.5 + (i // 2) * 0.95
        b = box(s, ax, ay, tw, 0.8, fill=T.SUNKEN, line=None, radius=0.1, name=f"Alternative {a}")
        card_text(b, a, 22, bold=True)
    box(s, rx, TOP + 2.45, rw, 1.85, fill=T.PRIMARY, line=None, radius=0.14, name="Difference box")
    tb(s, rx + 0.3, TOP + 2.55, rw - 0.5, 1.65,
       [("YENI IS BUILT DIFFERENTLY", {"size": 16, "bold": True, "color": T.ON_PRIMARY}),
        ("Rules in charge  ·  Safety first", {"size": 26, "bold": True, "color": T.ON_PRIMARY}),
        ("Silence by design  ·  Your data, erasable", {"size": 26, "bold": True, "color": T.ON_PRIMARY})],
       anchor=MSO_ANCHOR.MIDDLE, name="Difference text", space_after=4)
    tb(s, T.MARGIN_X, 6.55, T.CONTENT_W, 0.4,
       "Types of alternative, not a benchmark. No market-size figure yet.",
       size=16, color=T.INK_MUTED, name="Source line")
    draft_tag(s)
    notes(s, [
        "Our first market is working adults in India, through one wellness partner.",
        "Today they use general chatbots, habit apps, trackers or a human coach. We do not claim to beat them.",
        "We are built differently: rules in charge, and silence by design. (1:35 to 1:55)",
    ], "E10 intended users and pilot; E12 one wellness partner, none named; E30 types of alternative and how Yeni is built (no competitor analysis or benchmark); E13 no market-size figure.")


# 7. Current stage & traction --------------------------------------------------
def s7_traction(prs):
    s = head(prs, 7, "Current stage & traction", "Prototype built and tested. No users yet.")
    stages = ["Idea", "Prototype", "MVP", "Pilot", "Commercial"]
    gap = 0.3
    sw_ = (T.CONTENT_W - 4 * gap) / 5
    for i, st in enumerate(stages):
        x = T.MARGIN_X + i * (sw_ + gap)
        here = st == "Prototype"
        b = box(s, x, 1.95, sw_, 0.75, fill=T.PRIMARY if here else T.RAISED,
                line=T.PRIMARY if here else T.LINE, radius=0.1, line_w=1.5, name=f"Stage {st}")
        card_text(b, st, 22, color=T.ON_PRIMARY if here else T.INK_MUTED, bold=here)
        if here:
            tb(s, x, 2.72, sw_, 0.34, "WE ARE HERE", size=14, bold=True, color=T.PRIMARY,
               align=PP_ALIGN.CENTER, name="Stage marker")
    card(s, T.MARGIN_X, 3.45, 6.3, 3.0, "BUILT AND TESTED", [
        "Coach engine: goals, chat, safety, consent and erase, nudges, memory",
        "2,000+ automated tests passing",
        "Android app prototype",
        "Expert-knowledge pipeline (private prototype)",
    ], key="built", size=20, label_w=2.6)
    gx = T.MARGIN_X + 6.6
    gw = (T.CONTENT_W - 6.6 - 0.25) / 2
    tiles = [("0", "Users"), ("0", "Revenue"), ("0", "Pilots or LOIs"), ("0", "Funding raised", "Founder-funded")]
    for i, t in enumerate(tiles):
        stat(s, gx + (i % 2) * (gw + 0.25), 3.25 + (i // 2) * 1.6, gw, 1.45, *t)
    tb(s, T.MARGIN_X, 6.62, T.CONTENT_W, 0.4, "TRL 4, our own estimate. Test counts are team records, 5 Dec 2026.",
       size=16, color=T.INK_MUTED, name="Source line")
    draft_tag(s)
    notes(s, [
        "Where are we? A working prototype.",
        "The coach engine is built and passes over two thousand automated tests, and we have an Android app.",
        "No users or revenue yet, and no outside funding: the founders have funded it so far. (1:55 to 2:20)",
    ], "E02 slices 0 to 6 built, 2,030 tests on 5 Dec 2026, mostly with a fake model; E03 real-model checks; E06 Android prototype; E14 expert-knowledge pipeline, private prototype; E05 no users, pilots or revenue on record; E31 no funding raised, founder-funded (founder, 10 Dec 2026); E29 TRL estimate.")


# 8. What's next ---------------------------------------------------------------
def s8_next(prs):
    s = head(prs, 8, "What's next", "Next: clinician review, then a 10 to 20 person pilot.")
    steps = [("planned", "PLANNED", "Clinician and legal review"),
             ("planned", "PLANNED", "Developer pre-pilot"),
             ("planned", "PLANNED", "Pilot: 10 to 20 adults, one wellness partner"),
             ("planned", "PLANNED", "Decide who pays"),
             ("hyp", "VISION", "Expert routines; later, a device")]
    w, gap = 2.12, 0.33
    for i, (key, tag, text) in enumerate(steps):
        x = T.MARGIN_X + i * (w + gap)
        st = T.STATUS[key]
        box(s, x, 2.25, w, 2.2, fill=st["fill"], line=st["edge"], radius=0.14, line_w=1.25, dash=True,
            name=f"Milestone {i + 1}")
        pill(s, x + 0.15, 2.04, key, w=1.3, h=0.42, text=tag)
        tb(s, x + 0.15, 2.6, w - 0.3, 1.75, [(text, {"size": 22, "bold": True, "color": st["ink"]})],
           anchor=MSO_ANCHOR.MIDDLE, name=f"Milestone {i + 1} text")
        if i < len(steps) - 1:
            arrow(s, x + w + 0.02, 3.2, w=0.29, h=0.3)
    box(s, T.MARGIN_X, 4.85, T.CONTENT_W, 1.35, fill=T.RAISED, line=T.LINE, radius=0.14, name="Needs box")
    tb(s, T.MARGIN_X + 0.3, 4.95, T.CONTENT_W - 0.6, 1.15,
       [("WE NEED", {"size": 16, "bold": True, "color": T.GROWTH}),
        ("Clinician  ·  Doctor  ·  Nutritionist  ·  Data-protection counsel  ·  Hosting in Mumbai", {"size": 24, "bold": True})],
       anchor=MSO_ANCHOR.MIDDLE, name="Needs text", space_after=4)
    tb(s, T.MARGIN_X, 6.45, T.CONTENT_W, 0.4, "In order of work. No dates set yet.",
       size=16, color=T.INK_MUTED, name="Source line")
    draft_tag(s)
    notes(s, [
        "Next, a clinician reviews our safety wording.",
        "Then a pilot with ten to twenty working adults.",
        "Then we decide who pays. Later: routines from experts, and a companion device. (2:20 to 2:30)",
    ], "E09 safety wording not yet reviewed; E23 release gates; E05 developer pre-pilot planned; E10 pilot plan; E13 payer open; E20 outside roles needed; E17 Mumbai hosting planned; E26 vision. No dates are set (PMO/plans/INPUTS.md).")


# 9. Financial projections -----------------------------------------------------
def s9_financials(prs):
    s = head(prs, 9, "Financial projections", "Pre-revenue. The pilot will tell us who pays.")
    cw = (T.CONTENT_W - 0.6) / 3
    cards = [("planned", "REVENUE", [("None yet", {"size": 30, "bold": True}), "Projections after the pilot."], 1.7),
             ("hyp", "TO TEST IN THE PILOT", [("Who pays", {"size": 24, "bold": True}),
                                              "Person, employer or wellness partner",
                                              ("Model", {"size": 24, "bold": True}),
                                              "Subscription, freemium or paid coaching"], 3.0),
             ("planned", "UNIT ECONOMICS", [("To be measured", {"size": 30, "bold": True}),
                                            "AI cost per user and price, in the pilot."], 2.4)]
    for i, (key, label, lines, lw) in enumerate(cards):
        card(s, T.MARGIN_X + i * (cw + 0.3), TOP + 0.3, cw, 3.25, label, lines, key=key, size=20, label_w=lw)
    box(s, T.MARGIN_X, 5.85, T.CONTENT_W, 0.65, fill=T.SUNKEN, line=None, radius=0.1, name="Costs box")
    tb(s, T.MARGIN_X + 0.3, 5.87, T.CONTENT_W - 0.6, 0.6,
       [("Costs so far: founder-funded. No outside funding raised.", {"size": 22, "bold": True})],
       anchor=MSO_ANCHOR.MIDDLE, name="Costs text")
    draft_tag(s)
    notes(s, [
        "We are pre-revenue.",
        "The pilot will tell us who pays: the person, the employer or the wellness partner.",
        "No projection is shown because we have no pricing or cost data yet. (2:30 to 2:38)",
    ], "E13 business model and payer open, no pricing or cost model in the repo; E31 founder-funded, no outside funding (founder, 10 Dec 2026). No revenue curve by decision D5.")


# 10. The ask ------------------------------------------------------------------
def s10_ask(prs):
    s = head(prs, 10, "The ask", "Our ask: partners to take Yeni to its first pilot.")
    asks = [("Technology partners", None), ("Industry partners", None),
            ("A wellness partner", "for our pilot"), ("A clinical advisor", "to review safety wording"),
            ("An incubator", None)]
    gap = 0.2
    w = (T.CONTENT_W - 4 * gap) / 5
    tb(s, T.MARGIN_X, TOP + 0.1, T.CONTENT_W, 0.4, "WE ARE LOOKING FOR", size=16, bold=True, color=T.PRIMARY,
       name="Ask label")
    for i, (h, sub) in enumerate(asks):
        x = T.MARGIN_X + i * (w + gap)
        b = box(s, x, TOP + 0.6, w, 2.4, fill=T.PRIMARY, line=None, radius=0.14, name=f"Ask {h}")
        paras = [(h, {"size": 24, "bold": True, "color": T.ON_PRIMARY})]
        if sub:
            paras.append((sub, {"size": 18, "color": T.ON_PRIMARY}))
        card_text(b, paras, 24, color=T.ON_PRIMARY)
    box(s, T.MARGIN_X, TOP + 3.35, T.CONTENT_W, 1.0, fill=T.RAISED, line=T.LINE, radius=0.12, name="Funding box")
    tb(s, T.MARGIN_X + 0.3, TOP + 3.4, T.CONTENT_W - 0.6, 0.9,
       [("FUNDING", {"size": 16, "bold": True, "color": T.GROWTH}),
        ("Founder-funded to date.", {"size": 24, "bold": True})], anchor=MSO_ANCHOR.MIDDLE,
       name="Funding text", space_after=2)
    draft_tag(s)
    notes(s, [
        "Our ask today is partners.",
        "Technology partners, industry partners, a wellness partner for our pilot,",
        "a clinical advisor and an incubator. (2:38 to 2:48)",
    ], "Decision D1 (v4, founder, 10 Dec 2026): the ask is partners, not an amount. E12 wellness partner; E20 clinical roles; E31 founder-funded.")


# 11. Team ---------------------------------------------------------------------
def s11_team(prs):
    s = head(prs, 11, "Team", "The team building Yeni")
    n = len(T.TEAM)
    gap = 0.35
    w = (T.CONTENT_W - gap * (n - 1)) / n
    for i, p in enumerate(T.TEAM):
        x = T.MARGIN_X + i * (w + gap)
        box(s, x, TOP, w, 2.75, fill=T.RAISED, line=T.LINE, radius=0.14, name=f"Person {i + 1}")
        tb(s, x + 0.3, TOP + 0.15, w - 0.6, 2.45,
           [(p["name"], {"size": 28, "bold": True}), (p["role"], {"size": 22, "bold": True, "color": T.PRIMARY}),
            (p["experience"], {"size": 20}), (p["credential"], {"size": 20, "color": T.INK_MUTED})],
           name=f"Person {i + 1} text", space_after=6)
    box(s, T.MARGIN_X, 5.0, T.CONTENT_W, 1.05, fill=T.INK, line=None, radius=0.14, name="Close box")
    tb(s, T.MARGIN_X + 0.35, 5.05, T.CONTENT_W - 0.7, 0.95,
       [("Yeni: built to leave you alone.", {"size": 34, "bold": True, "color": T.SURFACE})],
       anchor=MSO_ANCHOR.MIDDLE, name="Close line")
    tb(s, T.MARGIN_X, 6.35, 9.5, 0.45, T.CONTACT, size=18, color=T.INK_MUTED, name="Contact line")
    pic = s.shapes.add_picture(str(LOGO), Inches(11.15), Inches(6.25), height=Inches(0.6))
    pic.name = "YENI logo"
    draft_tag(s)
    notes(s, [
        "We are [names].",
        "Yeni: built to leave you alone.",
        "Find us after the session. Thank you. (2:48 to 2:55)",
    ], "E19: names, roles, experience and credentials are placeholders until each person confirms them and their permission to be named (rule 27).")


def main():
    prs = Presentation()
    prs.slide_width = Inches(T.SLIDE_W)
    prs.slide_height = Inches(T.SLIDE_H)
    for fn in (s1_intro, s2_problem, s3_solution, s4_why_now, s5_tech, s6_market,
               s7_traction, s8_next, s9_financials, s10_ask, s11_team):
        fn(prs)
    assert len(prs.slides) == CORE_COUNT
    cp = prs.core_properties
    cp.title = f"YENI: {T.EVENT} pitch deck ({T.STATUS_LINE or 'final'})"
    cp.author = "YENI"
    cp.subject = f"{T.EVENT}, 3-minute pitch, organiser's 11-section format"
    cp.comments = "Built from the repository and EVIDENCE_REGISTER.md. See STORYBOARD.md and QA_REPORT.md."
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print("wrote", OUT, "slides:", len(prs.slides))


if __name__ == "__main__":
    main()
