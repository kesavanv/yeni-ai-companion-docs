"""Build the 3-minute pitch deck (editable PPTX with speaker notes), v2.

Run:  python build_deck.py            (writes ../output/<OUT_BASE>_Deck.pptx)
All colours, font and sizes come from theme.py.
Evidence IDs (E01..) refer to ../EVIDENCE_REGISTER.md.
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
CORE_COUNT = 4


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


def draft_tag(slide):
    if not T.STATUS_LINE:
        return
    s = box(slide, 11.43, 0.2, 1.3, 0.36, fill=T.SUNKEN, line=T.LINE_STRONG, radius=0.04,
            name="Draft tag", dash=True)
    card_text(s, [(T.STATUS_LINE, {"size": 14, "bold": True})], 14)


def label_tag(slide, x, y, w, text, key="hyp", h=0.38):
    return pill(slide, x, y, key, w=w, h=h, text=text)


def ptitle(slide, text):
    return tb(slide, T.MARGIN_X, T.MARGIN_TOP, 10.7, 1.15, text, size=TITLE_PITCH,
              bold=True, color=T.INK, name="Title", anchor=MSO_ANCHOR.TOP)


def s1_hook(prs):
    s = new_slide(prs)
    pic = s.shapes.add_picture(str(LOGO), Inches(T.MARGIN_X), Inches(0.55), width=Inches(1.9))
    pic.name = "YENI logo"
    bar = box(s, T.MARGIN_X, 2.0, 0.12, 2.55, fill=T.PRIMARY, line=None, radius=0, name="Accent bar")
    tb(s, 1.0, 1.85, 11.6, 2.9,
       [("Most of us know what to do.", {"size": 54, "bold": True, "color": T.INK}),
        ("We just don't keep doing it.", {"size": 54, "bold": True, "color": T.PRIMARY})],
       name="Title", anchor=MSO_ANCHOR.MIDDLE, space_after=6)
    tb(s, T.MARGIN_X, 5.05, T.CONTENT_W, 1.0,
       "Yeni is an AI coach that helps working adults keep one small daily habit going.",
       size=26, color=T.INK_MUTED, name="One-line pitch")
    label_tag(s, T.MARGIN_X, 6.35, 5.2, "OUR BELIEF. OUR PILOT WILL TEST IT.")
    draft_tag(s)
    notes(s, [
        "[Raise your own hand.] Raise your hand if you started a healthy habit this year and dropped it within a month.",
        "Most of us know what to do: sleep earlier, walk more. The hard part is keeping it going on a busy Tuesday.",
        "That is our belief, and our pilot will test it.",
        "Yeni is an AI coach that helps working adults keep one small daily habit going. (0:00 to 0:35)",
    ], "E01 product definition; E11 follow-through premise is a hypothesis with no user data (EVIDENCE_REGISTER.md).")


def phone_illustration(s, sx, sy, sw):
    """Native, editable chat illustration inside the phone screen. Labelled as an illustration."""
    tb(s, sx, sy + 0.08, sw, 0.4, "Yeni coach", size=18, bold=True, color=T.INK,
       align=PP_ALIGN.CENTER, name="Phone header")
    u = box(s, sx + 0.5, sy + 0.6, sw - 0.65, 0.85, fill=T.PRIMARY, line=None, radius=0.18, name="User bubble")
    card_text(u, "I want to sleep better. I never manage it.", 18, color=T.ON_PRIMARY, align=PP_ALIGN.LEFT)
    c = box(s, sx + 0.15, sy + 1.6, sw - 0.3, 1.15, fill=T.RAISED, line=T.LINE, radius=0.18, name="Coach bubble")
    card_text(c, "One small step? Phone out of the bedroom by 10:30 pm, for 5 nights.", 18, align=PP_ALIGN.LEFT)
    bw = (sw - 0.45) / 2
    a = box(s, sx + 0.15, sy + 2.9, bw, 0.52, fill=T.GROWTH, line=None, radius=0.12, name="Accept button")
    card_text(a, "Accept", 18, color=T.ON_GROWTH, bold=True)
    n = box(s, sx + 0.3 + bw, sy + 2.9, bw, 0.52, fill=T.RAISED, line=T.LINE_STRONG, radius=0.12, name="Not now button")
    card_text(n, "Not now", 18)
    tb(s, sx, sy + 3.6, sw, 0.38, "Next evening", size=18, color=T.INK_MUTED, align=PP_ALIGN.CENTER,
       name="Time divider")
    g = box(s, sx + 0.15, sy + 4.05, sw - 0.3, 0.8, fill=T.RAISED, line=T.LINE, radius=0.18, name="Nudge bubble")
    card_text(g, "Night 2: phone out by 10:30?", 18, align=PP_ALIGN.LEFT)


def s2_product(prs):
    s = new_slide(prs)
    ptitle(s, "Yeni suggests one small step. You decide.")
    px, py, pw, ph = 0.9, 1.4, 4.0, 5.4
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
        pic.name = "App screenshot"
        label_tag(s, px - 0.3, 6.92, pw + 0.6, "REAL SCREENSHOT: " + T.SCREENSHOT_LABEL, key="proto")
        visual_note = f"The phone shows a real screenshot: {T.SCREENSHOT_LABEL}."
    else:
        phone_illustration(s, sx, sy, sw)
        label_tag(s, px, 6.92, pw, "ILLUSTRATION, NOT A SCREENSHOT")
        visual_note = "The phone is an illustration of the chat flow, not a screenshot (rule 35)."
    steps = [
        ("You share a goal", "In plain words, in a chat."),
        ("Yeni proposes one small step", "Nothing changes until you accept."),
        ("A short nudge at the right time", "Or silence: late at night, or right after a chat."),
    ]
    for i, (h, sub) in enumerate(steps):
        y = 1.75 + i * 1.65
        c = box(s, 5.6, y + 0.05, 0.72, 0.72, fill=T.PRIMARY, line=None, radius=0, shape=MSO_SHAPE.OVAL,
                name=f"Step {i + 1} number")
        card_text(c, str(i + 1), 24, color=T.ON_PRIMARY, bold=True)
        tb(s, 6.6, y, 6.1, 1.4, [(h, {"size": 28, "bold": True}), (sub, {"size": 22, "color": T.INK_MUTED})],
           name=f"Step {i + 1} text", space_after=4)
    draft_tag(s)
    notes(s, [
        "Here is how it works. Priya, a software engineer, tells Yeni she wants to sleep better. Yeni does not lecture her.",
        "It suggests one small step: phone charging outside the bedroom by 10:30, for five nights. Nothing changes until she taps Accept.",
        "Then, the next evening, one short nudge.",
        "And if it is late at night, or she has just been chatting, Yeni stays silent. Silence is a decision it makes on purpose. (0:35 to 1:15)",
        visual_note + " Priya is an illustrative persona, not a user (E25).",
    ], "E06 Android prototype; E07 user accepts every change; E18 quiet hours 22:00 to 07:00 and no nudge right after chat; E25 persona.")


def s3_tech(prs):
    s = new_slide(prs)
    ptitle(s, "Code decides. AI only writes the words.")
    steps = [("YOU", "Your message"), ("CODE", "Safety check first"), ("CODE", "Rules decide"),
             ("AI", "AI writes the words"), ("CODE", "Output checked"), ("YOU", "You accept")]
    style = {"CODE": (T.PRIMARY_SOFT, T.PRIMARY, T.ON_PRIMARY_SOFT, False),
             "AI": (T.GROWTH_SOFT, T.GROWTH, T.ON_GROWTH_SOFT, True),
             "YOU": (T.RAISED, T.LINE_STRONG, T.INK, False)}
    bw, aw = 1.6, 0.5
    x = T.MARGIN_X
    for i, (who, label) in enumerate(steps):
        fill, edge, ink, dash = style[who]
        tb(s, x, 1.62, bw, 0.34, who, size=14, bold=True, color=ink, align=PP_ALIGN.CENTER,
           name=f"Actor {who}")
        b = box(s, x, 1.98, bw, 1.2, fill=fill, line=edge, radius=0.12, line_w=1.5, dash=dash,
                name=f"Flow {label}")
        card_text(b, label, 20, color=ink, bold=True)
        if i < len(steps) - 1:
            arrow(s, x + bw + 0.1, 2.43, w=0.3, h=0.3)
        x += bw + aw
    tb(s, T.MARGIN_X, 3.32, T.CONTENT_W, 0.45,
       "In a crisis, coaching stops and crisis help is shown.", size=20, color=T.INK_MUTED,
       name="Crisis caption")
    stats = [("135 of 135", "crisis test cases sent to the crisis path"),
             ("0", "sensitive facts remembered in 51 test chats"),
             ("0 rows", "left behind after a user is erased")]
    cw = (T.CONTENT_W - 2 * 0.3) / 3
    for i, (num, cap) in enumerate(stats):
        cx = T.MARGIN_X + i * (cw + 0.3)
        c = box(s, cx, 4.0, cw, 2.25, fill=T.RAISED, line=T.LINE, radius=0.14, name=f"Proof {i + 1}")
        tb(s, cx + 0.15, 4.12, cw - 0.3, 1.0, num, size=54, bold=True, color=T.PRIMARY,
           align=PP_ALIGN.CENTER, name=f"Proof {i + 1} number")
        tb(s, cx + 0.2, 5.15, cw - 0.4, 1.0, cap, size=20, color=T.INK, align=PP_ALIGN.CENTER,
           name=f"Proof {i + 1} caption")
    tb(s, T.MARGIN_X, 6.45, T.CONTENT_W, 0.45,
       "Our own synthetic tests, 5 Dec 2026 (crisis and memory sets on a real AI model). Not real users.",
       size=18, color=T.INK_MUTED, name="Source line")
    draft_tag(s)
    notes(s, [
        "In a plain chatbot, the model decides everything. For personal health habits we wanted more care, so in Yeni, code decides and the AI only writes the words.",
        "Every message goes through a safety check first. If someone is in crisis, coaching stops and they are shown crisis help.",
        "The AI can propose a change, but it cannot save anything: rules check it, and the user accepts it.",
        "We test this hard. 135 of 135 crisis test cases went to the crisis path. In 51 test chats full of sensitive details, it remembered nothing it should not.",
        "These are our own synthetic tests, not real users. (1:15 to 2:05)",
    ], "E07 code decides; E08 safety order and crisis path; E03 real-model checks on 5 Dec 2026 (team records in HANDOFF.md, not re-run for this deck); E16 erase test zero rows.")


def s4_ask(prs):
    s = new_slide(prs)
    ptitle(s, "Built and tested. Next: a pilot with 10 to 20 people.")
    cols = [
        ("built", "BUILT AND TESTED", [("Coaching engine with safety, consent and erase", {}),
                                       ("Android prototype", {}),
                                       ("No real users yet", {"bold": True})]),
        ("planned", "NEXT", [("Clinician review of safety wording", {}),
                             ("Pilot: 10 to 20 working adults through one wellness partner", {})]),
        ("planned", "THEN", [("Pre-seed conversations, with pilot results", {})]),
    ]
    cw, gap = 3.6, 0.665
    for i, (key, label, lines) in enumerate(cols):
        cx = T.MARGIN_X + i * (cw + gap)
        st = T.STATUS[key]
        c = box(s, cx, 1.85, cw, 2.3, fill=st["fill"], line=st["edge"], radius=0.14, line_w=1.25,
                dash=(key == "planned"), name=f"Stage {label}")
        pill(s, cx + 0.2, 1.63, key, w=2.6, h=0.42, text=label)
        tb(s, cx + 0.2, 2.22, cw - 0.4, 1.85,
           [(t, {"size": 20, "bold": o.get("bold", False), "color": st["ink"]}) for t, o in lines],
           name=f"Stage {label} text", space_after=6)
        if i < 2:
            arrow(s, cx + cw + 0.17, 2.85, w=0.33, h=0.33)
    a = box(s, T.MARGIN_X, 4.5, T.CONTENT_W, 1.5, fill=T.PRIMARY, line=None, radius=0.14, name="Ask box")
    card_text(a, [("OUR ASK TODAY: THREE INTRODUCTIONS", {"size": 16, "bold": True}),
                  ("A wellness partner   ·   An incubator   ·   A clinical advisor", {"size": 32, "bold": True})],
              32, color=T.ON_PRIMARY, align=PP_ALIGN.LEFT)
    a.text_frame.margin_left = Inches(0.35)
    tb(s, T.MARGIN_X, 6.25, T.CONTENT_W, 0.45,
       "[Presenter name]   |   [verified email or phone]   (to confirm before 13 Dec)",
       size=18, color=T.INK_MUTED, name="Contact line")
    draft_tag(s)
    notes(s, [
        "Where are we? The engine is built and tested, and we have an Android prototype. We have no real users yet; that is the next step.",
        "With one wellness partner, we want to run a pilot with 10 to 20 working adults, after a clinician reviews our safety wording.",
        "With pilot results, we will open pre-seed conversations.",
        "Today we are asking for three introductions: a wellness partner, an incubator and a clinical advisor. I am [name]. Please find me after the session. Thank you. (2:05 to 3:00)",
    ], "E02 slices 0 to 6 built; E06 Android prototype; E05 no real users; E09 safety wording unreviewed; E10 pilot plan; E20 roles needed. Pre-seed after the pilot is the team's decision D1 (DECK_BRIEF.md), not a fact.")


def main():
    prs = Presentation()
    prs.slide_width = Inches(T.SLIDE_W)
    prs.slide_height = Inches(T.SLIDE_H)
    for fn in (s1_hook, s2_product, s3_tech, s4_ask):
        fn(prs)
    cp = prs.core_properties
    cp.title = f"YENI: {T.EVENT} pitch deck ({T.STATUS_LINE or 'final'})"
    cp.author = "YENI"
    cp.subject = f"{T.EVENT}, 3-minute pitch"
    cp.comments = "Built from the repository and EVIDENCE_REGISTER.md. See QA_REPORT.md."
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print("wrote", OUT, "slides:", len(prs.slides))


if __name__ == "__main__":
    main()
