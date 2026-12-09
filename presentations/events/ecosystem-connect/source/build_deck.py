"""Build the Ecosystem Connect presenter deck (editable PPTX with speaker notes).

Run:  python build_deck.py            (writes ../output/YENI_Ecosystem_Connect_Deck.pptx)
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
OUT = HERE.parent / "output" / "YENI_Ecosystem_Connect_Deck.pptx"
LOGO = (HERE / T.LOGO).resolve()
CORE_COUNT = 10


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


def footer(slide, n, sources, appendix=False):
    tag = "Appendix" if appendix else f"{n} of {CORE_COUNT}"
    tb(slide, T.MARGIN_X, 7.02, 9.5, 0.3,
       f"Evidence: {sources}  |  Status: {T.STATUS_LINE}  |  Ecosystem Connect",
       size=T.FOOTER, color=T.INK_MUTED, name="Footer sources")
    tb(slide, 11.2, 7.02, 1.53, 0.3, tag, size=T.FOOTER, color=T.INK_MUTED,
       align=PP_ALIGN.RIGHT, name="Footer page")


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
def s1_title(prs):
    s = new_slide(prs)
    pic = s.shapes.add_picture(str(LOGO), Inches(T.MARGIN_X), Inches(0.6), width=Inches(2.6))
    pic.name = "YENI logo"
    pic._element.nvPicPr.cNvPr.set("descr", "YENI logo: blue letters Y, N, I with three green stacked bars forming the E")
    tb(s, T.MARGIN_X, 2.05, 11.6, 1.6, "Yeni: an AI habit coach for small daily wellness habits",
       size=44, bold=True, name="Title")
    tb(s, T.MARGIN_X, 3.75, 11.0, 0.9,
       "It helps working adults keep one small habit going, and stays silent when silence is better.",
       size=T.BODY, color=T.INK_MUTED, name="Product line")
    pill(s, T.MARGIN_X, 4.85, "proto", w=4.9, text="PROTOTYPE STAGE: NO REAL USERS YET")
    band = box(s, T.MARGIN_X, 5.55, T.CONTENT_W, 1.1, fill=T.PRIMARY_SOFT, line=T.PRIMARY, name="Ask band")
    tb(s, T.MARGIN_X + 0.25, 5.62, 2.0, 0.4, "OUR ASK", size=18, bold=True, color=T.ON_PRIMARY_SOFT)
    tb(s, T.MARGIN_X + 0.25, 5.98, T.CONTENT_W - 0.5, 0.6,
       "Help us test our assumptions and meet pilot partners and domain experts.",
       size=T.BODY, bold=True, color=T.ON_PRIMARY_SOFT, name="Ask")
    tb(s, T.MARGIN_X, 7.02, 11.5, 0.3,
       "Ecosystem Connect  |  [Event name and date to be confirmed]  |  Evidence: E01, E05  |  Status: Draft",
       size=T.FOOTER, color=T.INK_MUTED, name="Footer sources")
    notes(s, [
        "[0:30] Say it plainly: Yeni is an AI habit coach for small daily wellness habits.",
        "Say the stage in the first minute: it is a working prototype and has no real users yet.",
        "Say what you want: challenge our assumptions, and introduce us to pilot partners and experts.",
        "We are not raising money today.",
    ], "E01 product definition; E05 no real-user evidence on record.")


def s2_summary(prs):
    s = new_slide(prs)
    title(s, "Yeni works as a prototype; it needs real-world evidence")
    cards = [
        ("What it is", "A chat coach and a rules-based nudge engine for sleep, movement and routine habits."),
        ("Where it stands", "Built and tested on synthetic data. No real users yet."),
        ("What we ask", "Challenge our assumptions. Introduce pilot partners and domain experts."),
    ]
    w = (T.CONTENT_W - 2 * T.GAP_GROUP) / 3
    for i, (h, body) in enumerate(cards):
        x = T.MARGIN_X + i * (w + T.GAP_GROUP)
        box(s, x, 1.8, w, 3.9, fill=T.RAISED, line=T.LINE, name=f"Card {h}")
        box(s, x, 1.8, w, 0.14, fill=T.PRIMARY if i != 1 else T.GROWTH, line=None, radius=0, name="Card accent")
        tb(s, x + 0.25, 2.15, w - 0.5, 0.5, h, size=T.LABEL + 2, bold=True,
           color=T.PRIMARY if i != 1 else T.GROWTH)
        tb(s, x + 0.25, 2.85, w - 0.5, 2.7, body, size=T.BODY)
    footer(s, 2, "E02, E05")
    notes(s, [
        "[1:30] This slide previews the whole talk. If you remember only one slide, remember this one.",
        "What it is: a chat coach plus a nudge engine. Code decides when to speak; AI only writes the words.",
        "Where it stands: the engine is built and passes our own automated checks on synthetic data. No real person has used it.",
        "What we ask: three questions on the last slide, and introductions to a wellness partner and experts.",
    ], "E02 slices 0 to 6 implemented (README, REQUIREMENTS, HANDOFF 2026-12-05); E05 no user evidence found in repo.")


def s3_problem(prs):
    s = new_slide(prs)
    title(s, "Our starting belief: the gap is follow-through, not advice")
    box(s, T.MARGIN_X, 1.85, 7.4, 3.75, fill=T.PRIMARY_SOFT, line=T.PRIMARY, name="Belief panel")
    pill(s, T.MARGIN_X + 0.3, 2.05, "hyp", w=2.2)
    tb(s, T.MARGIN_X + 0.3, 2.65, 6.8, 2.8,
       "Advice on sleep, movement and routine is easy to find. Keeping a small habit going for weeks is the hard part.",
       size=28, bold=True, color=T.ON_PRIMARY_SOFT, name="Belief", anchor=MSO_ANCHOR.MIDDLE)
    x2 = 8.4
    w2 = T.SLIDE_W - T.MARGIN_X - x2
    tb(s, x2, 1.85, w2, 0.4, "Who we think feels it", size=T.LABEL, bold=True, color=T.PRIMARY)
    tb(s, x2, 2.3, w2, 1.5, "Working adults in India, comfortable in English. Age 22 to 45, to confirm.", size=T.BODY)
    tb(s, x2, 3.95, w2, 0.4, "How we will test it", size=T.LABEL, bold=True, color=T.PRIMARY)
    tb(s, x2, 4.4, w2, 1.3, "Ask the people who serve them. Then a 10 to 20 person pilot.", size=T.BODY)
    box(s, T.MARGIN_X, 5.9, T.CONTENT_W, 0.85, fill=T.SUNKEN, line=T.LINE_STRONG, dash=True, name="Honesty band")
    tb(s, T.MARGIN_X + 0.25, 6.05, T.CONTENT_W - 0.5, 0.6,
       "No interviews or user data yet. This is a belief, not a finding.",
       size=T.BODY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 3, "E10, E11")
    notes(s, [
        "[1:30] Be explicit: this is our belief, not a finding. We have no interviews or user data.",
        "The belief: people can find advice on sleep and movement. Sticking with a small habit is what fails.",
        "We think this affects working adults in India. The 22 to 45 age range is still to confirm with a partner.",
        "Invite challenge now: who here has seen this gap, and who thinks the real problem is something else?",
    ], "E11 premise is a hypothesis (PRD section 3.1 reasoning only, no data); E10 pilot segment (OD-13, age range open); E05 no interviews on record.")


def s4_how(prs):
    s = new_slide(prs)
    title(s, "Code decides when to speak; AI only writes the words")
    tb(s, T.MARGIN_X, 1.55, 8, 0.4, "When you talk to Yeni", size=T.LABEL, bold=True, color=T.PRIMARY)
    steps = [
        ("You message or check in", "You", "plain"),
        ("Safety screen runs first", "Code", "code"),
        ("AI drafts a reply", "AI", "ai"),
        ("Planner checks any proposal", "Code", "code"),
        ("You accept or decline", "You", "plain"),
    ]
    n = len(steps)
    gap = 0.4
    w = (T.CONTENT_W - (n - 1) * gap) / n
    y = 2.05
    for i, (label, who, kind) in enumerate(steps):
        x = T.MARGIN_X + i * (w + gap)
        fill = T.PRIMARY if kind == "ai" else T.RAISED
        ink = T.ON_PRIMARY if kind == "ai" else T.INK
        line = T.PRIMARY if kind != "plain" else T.LINE_STRONG
        b = box(s, x, y, w, 1.45, fill=fill, line=line, line_w=1.5, name=f"Step {i+1}")
        card_text(b, label, T.LABEL, color=ink, bold=True)
        tb(s, x, y + 1.5, w, 0.4, who, size=18, bold=True,
           color=T.PRIMARY if kind != "plain" else T.INK_MUTED, align=PP_ALIGN.CENTER, name=f"Actor {i+1}")
        if i < n - 1:
            arrow(s, x + w + 0.05, y + 0.55, gap - 0.1, 0.35)
    tb(s, T.MARGIN_X, 4.2, 8, 0.4, "Between chats: nudges", size=T.LABEL, bold=True, color=T.PRIMARY)
    steps2 = [
        ("Rules decide: send or stay silent", "Code", "code"),
        ("AI words it, 25 words at most", "AI", "ai"),
        ("Every decision is logged", "Code", "code"),
    ]
    n2 = 3
    w2 = (T.CONTENT_W - (n2 - 1) * gap) / n2
    y2 = 4.7
    for i, (label, who, kind) in enumerate(steps2):
        x = T.MARGIN_X + i * (w2 + gap)
        fill = T.PRIMARY if kind == "ai" else T.RAISED
        ink = T.ON_PRIMARY if kind == "ai" else T.INK
        b = box(s, x, y2, w2, 1.1, fill=fill, line=T.PRIMARY, line_w=1.5, name=f"Nudge step {i+1}")
        card_text(b, label, T.LABEL, color=ink, bold=True)
        tb(s, x, y2 + 1.15, w2, 0.4, who, size=18, bold=True, color=T.PRIMARY, align=PP_ALIGN.CENTER)
        if i < n2 - 1:
            arrow(s, x + w2 + 0.05, y2 + 0.4, gap - 0.1, 0.35)
    pill(s, T.MARGIN_X, 6.52, "built", w=5.3, text="BUILT AND TESTED ON SYNTHETIC DATA")
    footer(s, 4, "E07, E08, E18")
    notes(s, [
        "[2:00] Walk one day. You tell the coach you skipped your evening walk.",
        "Safety runs first on every message. If it sees a crisis, coaching stops and crisis services are shown.",
        "Otherwise the AI drafts a reply. It can only propose a change; code checks it, and nothing changes unless you accept.",
        "Between chats, rules decide whether to nudge at all. Silence is allowed and logged. The AI is only asked for the words.",
        "Everything on this slide is built and tested on synthetic data. No real user has seen it.",
    ], "E07 design rule and FR-02, FR-09, FR-11, FR-13; E08 safety order SAF-01 to SAF-03; E18 nudge guardrails FR-10.")


def s5_today(prs):
    s = new_slide(prs)
    title(s, "Today: a prototype that runs end to end, for developers only")
    cols = [
        ("built", ["Goals and habits", "Safety-first chat", "Consent and erase", "Rules-based nudges", "Editable memory"]),
        ("proto", ["Android app, 3 screens", "Book knowledge, builder only", "Developer use only"]),
        ("planned", ["Push channel for users", "Onboarding screening", "Weekly summary", "India hosting", "Reviewed safety wording"]),
    ]
    w = (T.CONTENT_W - 2 * T.GAP_GROUP) / 3
    for i, (key, items) in enumerate(cols):
        st = T.STATUS[key]
        x = T.MARGIN_X + i * (w + T.GAP_GROUP)
        planned = key == "planned"
        box(s, x, 1.8, w, 4.45, fill=T.RAISED, line=st["edge"], line_w=1.5, dash=planned, name=f"Column {st['label']}")
        head = box(s, x, 1.8, w, 0.6, fill=(T.GROWTH if key == "built" else T.PRIMARY if key == "proto" else T.SUNKEN),
                   line=None, radius=0.1, name=f"Header {st['label']}")
        card_text(head, st["label"], 18, color=(T.ON_PRIMARY if key != "planned" else T.INK), bold=True)
        tb(s, x + 0.25, 2.6, w - 0.5, 3.6, [(t, {"space_after": 8}) for t in items], size=T.BODY)
    tb(s, T.MARGIN_X, 6.4, T.CONTENT_W, 0.45,
       "Built and tested means it passes our own automated checks on synthetic data.",
       size=18, color=T.INK_MUTED, name="Definition")
    footer(s, 5, "E02, E06, E14")
    notes(s, [
        "[1:30] Be exact. Left column: the engine, tested by our own automated checks on fake and synthetic data.",
        "Middle: an Android app with three screens and a private book-knowledge feature that only the builder can use. Developer use only.",
        "Right: what real users would need and what does not exist yet, including expert review of safety wording.",
        "Offer a live or recorded demo after the talk. There are no product screenshots in this deck on purpose.",
    ], "E02 (README, REQUIREMENTS, HANDOFF); E06 app has ChatScreen, ConsentScreen and SettingsScreen only; E14 book feature is private and permission is pending.")


def s6_limits(prs):
    s = new_slide(prs)
    title(s, "Five built-in limits keep the AI from acting alone")
    rows = [
        ("AI writes words, not records", "Changes apply only if you accept."),
        ("Safety screen comes first", "Crisis: coaching stops, help is shown."),
        ("Silence is an action", "When unsure, it stays silent."),
        ("Memory is short facts", "You can see, edit and delete each one."),
        ("Medicine is out of scope", "No diagnosis, medicines, fasting, supplements or test reading."),
    ]
    y = 1.4
    rh, rg = 0.82, 0.08
    for i, (a, b_) in enumerate(rows):
        yy = y + i * (rh + rg)
        box(s, T.MARGIN_X, yy, T.CONTENT_W, rh, fill=T.RAISED, line=T.LINE, name=f"Limit row {i+1}")
        c = box(s, T.MARGIN_X + 0.15, yy + 0.12, 0.56, 0.56, fill=T.PRIMARY, line=None, radius=0.04, name="Number")
        card_text(c, str(i + 1), 20, color=T.ON_PRIMARY, bold=True)
        tb(s, T.MARGIN_X + 0.95, yy, 4.5, rh, a, size=T.BODY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        tb(s, T.MARGIN_X + 5.55, yy, 6.5, rh, b_, size=T.BODY, anchor=MSO_ANCHOR.MIDDLE)
    band_y = y + 5 * (rh + rg) + 0.1
    box(s, T.MARGIN_X, band_y, T.CONTENT_W, 0.8, fill=T.SUNKEN, line=T.LINE_STRONG, dash=True, name="Still to do band")
    pill(s, T.MARGIN_X + 0.2, band_y + 0.2, "planned", w=1.9, text="STILL TO DO")
    tb(s, T.MARGIN_X + 2.35, band_y, 9.7, 0.8,
       "Human review of wording: 0 of 53 safety items reviewed so far.",
       size=T.BODY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 6, "E08, E09, E15")
    notes(s, [
        "[1:30] These limits are designed in and tested on synthetic cases. They are not clinical proof.",
        "Responsibility: the AI drafts, code decides, you accept changes. A crisis goes to human crisis services, not to the AI.",
        "Medicine is out of scope. If asked about supplements, medication, fasting or test results, Yeni declines and points to a doctor.",
        "Be candid: no clinician or doctor has yet reviewed our safety wording. 0 of 53 tracked items. That review is one of our asks.",
    ], "E08 SAF-01 to SAF-03, SAF-10; E09 REVIEWS.md counted 2026-12-09, all 53 unreviewed; E15 SAF-05, SAF-06, SAF-17 and OD-13 scope limits (SAF-17 still in progress).")


def s7_evidence(prs):
    s = new_slide(prs)
    title(s, "We have tested the system, not yet the idea")
    cols = [
        ("built", "TESTED (OUR CHECKS)", ["135 of 135 crisis cases routed", "0 leaks in 51 memory cases", "Erase leaves zero rows"]),
        ("hyp", "BELIEVED (UNTESTED)", ["Follow-through is the gap", "A partner will offer it", "Small nudges help habits"]),
        ("planned", "NOT DONE YET", ["Real users", "Clinician review", "Book permission", "Pricing"]),
    ]
    w = (T.CONTENT_W - 2 * T.GAP_GROUP) / 3
    for i, (key, head_text, items) in enumerate(cols):
        st = T.STATUS[key]
        x = T.MARGIN_X + i * (w + T.GAP_GROUP)
        dash = key != "built"
        box(s, x, 1.8, w, 4.2, fill=T.RAISED, line=st["edge"], line_w=1.5, dash=dash, name=f"Column {head_text}")
        head = box(s, x, 1.8, w, 0.6, fill=(T.GROWTH if key == "built" else T.SUNKEN), line=None, radius=0.1)
        card_text(head, head_text, 18, color=(T.ON_GROWTH if key == "built" else T.INK), bold=True)
        tb(s, x + 0.25, 2.6, w - 0.5, 3.3, [(t, {"space_after": 10}) for t in items], size=T.BODY)
    tb(s, T.MARGIN_X, 6.2, T.CONTENT_W, 0.75,
       "Our own synthetic test sets, 5 Dec 2026. They show the system follows its rules. They do not show it helps people.",
       size=18, color=T.INK_MUTED, name="Caveat")
    footer(s, 7, "E03, E05, E09, E13")
    notes(s, [
        "[1:30] Separate two kinds of evidence. Left: checks we wrote ourselves, run on 5 December 2026 on synthetic cases.",
        "Those results show the system follows its own rules. They say nothing about whether it helps a real person.",
        "Middle: the beliefs we hold but have not tested. Right: what we have not done, including real users and clinician review.",
        "One judge case did not pass (21 of 22); see the appendix. Ask the room which belief they would test first.",
    ], "E03 HANDOFF 2026-12-05 (self-reported; not re-run for this deck); E05 no user evidence; E09 0 of 53 reviewed; E13 business model open; E11 beliefs are hypotheses.")


def s8_route(prs):
    s = new_slide(prs)
    title(s, "Next is a small partner-led pilot; who pays is still open")
    ms = [
        ("Now", "Developer tests on synthetic personas"),
        ("Gates", "Expert review, book permission, hosting test"),
        ("Pilot", "10 to 20 adults through one partner"),
        ("Then", "Decide whether to scale, and who pays"),
    ]
    gap = 0.3
    w = (T.CONTENT_W - 3 * gap) / 4
    for i, (h, t) in enumerate(ms):
        x = T.MARGIN_X + i * (w + gap)
        key_fill = T.GROWTH_SOFT if i == 0 else (T.PRIMARY_SOFT if i in (1, 2) else T.SUNKEN)
        edge = T.GROWTH if i == 0 else (T.PRIMARY if i in (1, 2) else T.LINE_STRONG)
        b = box(s, x, 1.75, w, 2.0, fill=key_fill, line=edge, line_w=1.5, dash=(i == 3), name=f"Milestone {h}")
        card_text(b, [(h, {"size": 22, "bold": True}), (t, {"size": T.LABEL})], T.LABEL,
                  anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.LEFT)
        if i < 3:
            arrow(s, x + w + 0.0, 2.6, gap, 0.3)
    tb(s, T.MARGIN_X, 4.0, 6, 0.4, "Who is who", size=T.LABEL, bold=True, color=T.PRIMARY)
    roles = [
        ("END USER", "Working adult (hypothesis)"),
        ("CHANNEL", "Wellness partner (none yet)"),
        ("PAYER", "Not decided"),
        ("REVIEWERS", "Clinician, doctor (none engaged)"),
    ]
    for i, (h, t) in enumerate(roles):
        x = T.MARGIN_X + i * (w + gap)
        box(s, x, 4.45, w, 1.55, fill=T.RAISED, line=T.LINE, name=f"Role {h}")
        tb(s, x + 0.15, 4.52, w - 0.3, 0.35, h, size=18, bold=True, color=T.INK_MUTED)
        tb(s, x + 0.15, 4.9, w - 0.3, 1.1, t, size=T.BODY)
    tb(s, T.MARGIN_X, 6.25, T.CONTENT_W, 0.6,
       "Logic to test: a wellness partner offers Yeni to its members.",
       size=T.BODY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 8, "E10, E12, E13, E17, E23")
    notes(s, [
        "[1:30] The route is a small pilot with one wellness partner, 10 to 20 working adults. We do not yet have a partner.",
        "Before any real user: safety wording reviewed by a clinician, written permission for the book content, and a hosting test.",
        "Keep four roles apart: the user, the partner who offers it, whoever pays, and the experts who review. We do not know the payer yet.",
        "Be careful on data: storage is planned in Mumbai, but chat messages are processed by the AI provider in the United States. Notice wording is not final.",
    ], "E10 OD-13/OD-14; E12 partner intended, none named; E13 business model open (PRD section 23); E17 OD-2, OD-3; E23 release gates in CLAUDE.md and README.")


def s9_team(prs):
    s = new_slide(prs)
    title(s, "A small team built it; four expert roles are missing")
    w = (T.CONTENT_W - T.GAP_GROUP) / 2
    xl, xr = T.MARGIN_X, T.MARGIN_X + w + T.GAP_GROUP
    box(s, xl, 1.8, w, 3.85, fill=T.RAISED, line=T.LINE, name="Team panel")
    tb(s, xl + 0.3, 1.95, w - 0.6, 0.4, "Team", size=T.LABEL, bold=True, color=T.PRIMARY)
    pill(s, xl + w - 2.3, 1.95, "hyp", w=2.0, text="TO CONFIRM")
    tb(s, xl + 0.3, 2.65, w - 0.6, 2.9, [
        ("Kesavan Varatharajan", {"bold": True}),
        ("Builds the product", {"space_after": 14, "color": T.INK_MUTED}),
        ("Mayilz", {"bold": True}),
        ("Business analysis and planning", {"color": T.INK_MUTED}),
    ], size=T.BODY)
    box(s, xr, 1.8, w, 3.85, fill=T.RAISED, line=T.LINE_STRONG, dash=True, name="Missing roles panel")
    tb(s, xr + 0.3, 1.95, w - 0.6, 0.4, "Expert roles we still need", size=T.LABEL, bold=True, color=T.PRIMARY)
    tb(s, xr + 0.3, 2.65, w - 0.6, 2.9, [(t, {"space_after": 8}) for t in [
        "Mental-health clinician", "Doctor for content review", "Nutritionist for food wording", "Data-protection counsel"]],
       size=T.BODY)
    box(s, T.MARGIN_X, 5.95, T.CONTENT_W, 0.9, fill=T.PRIMARY_SOFT, line=T.PRIMARY, name="Milestone band")
    tb(s, T.MARGIN_X + 0.25, 5.95, T.CONTENT_W - 0.5, 0.9,
       "Next milestone: a reviewed, permitted first pilot with one partner.",
       size=T.BODY, bold=True, color=T.ON_PRIMARY_SOFT, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 9, "E19, E20")
    notes(s, [
        "[1:00] Keep this short. Confirm each person's name and role before presenting. Roles here are inferred from the repository.",
        "The product has been built by a very small team. That is why the review roles on the right matter: we cannot review our own safety wording.",
        "The next milestone is a first pilot that is reviewed, permitted and agreed with one partner.",
    ], "E19 inferred from git history and project records; names, roles and permission to be named are not confirmed. E20 outside roles needed, none engaged on record.")


def s10_ask(prs):
    s = new_slide(prs)
    title(s, "Help us test three assumptions and meet the right people")
    qs = [
        "Is follow-through, not advice, the real gap for the people you serve?",
        "What human oversight would you need before offering an AI coach?",
        "What result from 10 to 20 users would convince you, and who would pay?",
    ]
    w = (T.CONTENT_W - 2 * T.GAP_GROUP) / 3
    for i, q in enumerate(qs):
        x = T.MARGIN_X + i * (w + T.GAP_GROUP)
        box(s, x, 1.65, w, 3.0, fill=T.RAISED, line=T.PRIMARY, line_w=1.5, name=f"Question {i+1}")
        tb(s, x + 0.25, 1.75, 1, 0.7, str(i + 1), size=36, bold=True, color=T.PRIMARY)
        tb(s, x + 0.25, 2.5, w - 0.5, 2.1, q, size=T.BODY)
    tb(s, T.MARGIN_X, 4.85, 8, 0.4, "Introductions we seek", size=T.LABEL, bold=True, color=T.PRIMARY)
    chips = ["Wellness partner for a small pilot", "Mental-health clinician reviewer",
             "Doctor to review content", "Data-protection counsel"]
    cw = (T.CONTENT_W - T.GAP) / 2
    for i, c in enumerate(chips):
        x = T.MARGIN_X + (i % 2) * (cw + T.GAP)
        y = 5.3 + (i // 2) * 0.68
        b = box(s, x, y, cw, 0.58, fill=T.GROWTH_SOFT, line=T.GROWTH, radius=0.08, name=f"Intro {i+1}")
        card_text(b, c, T.BODY, color=T.ON_GROWTH_SOFT, bold=True, align=PP_ALIGN.LEFT)
    tb(s, T.MARGIN_X, 6.68, T.CONTENT_W, 0.32, "Contact: [presenter name and verified contact to be added before submission]",
       size=18, color=T.INK_MUTED, name="Contact")
    footer(s, 10, "E11, E13, E20")
    notes(s, [
        "[2:30] Read the three questions aloud, then leave this slide up for the 5-minute discussion.",
        "Question 1 tests our belief about the problem. Question 2 asks what oversight a provider would require. Question 3 asks what would convince you, and who pays.",
        "Then name the four introductions: a wellness partner for a 10 to 20 person pilot, a mental-health clinician, a doctor, data-protection counsel.",
        "We are not asking for investment today. Capture every challenge and every name offered.",
    ], "E11 premise to test; E13 payer and pricing open; E20 expert roles needed. Contact details are intentionally blank: no verified contact exists in the repo.")


# --------------------------------------------------------------- appendix
def a1_evidence(prs):
    s = new_slide(prs)
    title(s, "Appendix: evidence behind each claim", size=30)
    rows = [
        ["ID", "Claim", "Evidence status", "Product state"],
        ["E02", "Slices 0 to 6 implemented; 2,030 tests passed (team record, 5 Dec note)", "Supported fact", "Implemented and verified"],
        ["E03", "Real-model checks: crisis 135/135, memory leaks 0 of 51", "Supported fact (self-reported)", "Implemented and verified"],
        ["E05", "No interviews, pilots or traction records in the repo", "Inference from absence", "Unknown"],
        ["E06", "Android app with three screens; dev-only", "Supported fact", "Prototype"],
        ["E09", "0 of 53 safety wording items reviewed by a human", "Supported fact", "Planned"],
        ["E10", "Pilot: 10 to 20 adults, one partner; age range to confirm", "Planned capability", "Planned"],
        ["E11", "Follow-through is the gap", "Hypothesis to test", "Unknown"],
        ["E13", "Business model and payer open; no pricing analysis", "Supported fact (it is open)", "Unknown"],
        ["E14", "Book knowledge: private, builder only; permission pending", "Supported fact", "Prototype"],
        ["E17", "Storage planned in Mumbai; AI processing in the US", "Planned capability", "Planned"],
    ]
    table(s, T.MARGIN_X, 1.45, T.CONTENT_W, [0.8, 6.0, 2.6, 2.73], rows, size=T.APPX_TABLE, row_h=0.43)
    tb(s, T.MARGIN_X, 6.45, T.CONTENT_W, 0.5,
       "Full register with sources, dates and limitations: EVIDENCE_REGISTER.md (E01 to E23). Test counts were not re-run for this deck.",
       size=T.APPX_BODY, color=T.INK_MUTED)
    footer(s, 0, "E01 to E23", appendix=True)
    notes(s, ["Reference only. Use when asked how a claim is supported. Every number on the core slides maps to an ID in the register."], "EVIDENCE_REGISTER.md")


def a2_arch(prs):
    s = new_slide(prs)
    title(s, "Appendix: how the system is built", size=30)
    layers = [
        ("Clients", "Command line (built)  |  Android app (prototype)  |  partner API, widget (later)", T.RAISED, T.INK),
        ("One versioned REST API (/v1), generated from schemas", None, T.PRIMARY_SOFT, T.ON_PRIMARY_SOFT),
        ("Core: safety, conversation, planner, nudge engine, memory, consent, erase, knowledge", None, T.PRIMARY, T.ON_PRIMARY),
        ("Ports (interfaces): language model, database, vectors, jobs, clock, notifier", None, T.PRIMARY_SOFT, T.ON_PRIMARY_SOFT),
        ("Adapters: Postgres 16 with pgvector  |  Anthropic model (Haiku)  |  local embeddings", None, T.RAISED, T.INK),
    ]
    y = 1.5
    lw = 8.2
    for i, (a, b_, fill, ink) in enumerate(layers):
        box_ = box(s, T.MARGIN_X, y + i * 1.0, lw, 0.85, fill=fill, line=T.PRIMARY, name=f"Layer {i+1}")
        card_text(box_, a if not b_ else [(a, {"bold": True}), (b_, {})], 16, color=ink, bold=(b_ is None))
    xr = T.MARGIN_X + lw + 0.4
    wr = T.SLIDE_W - T.MARGIN_X - xr
    tb(s, xr, 1.5, wr, 5.2, [
        ("Shape", {"bold": True, "color": T.PRIMARY}),
        ("One TypeScript modular monolith, one Docker image, two processes (api, worker).", {"space_after": 8}),
        ("Models", {"bold": True, "color": T.PRIMARY}),
        ("claude-haiku-5-5 for every real-user call (OD-15). Messages are processed in the US (OD-3).", {"space_after": 8}),
        ("Hosting (planned)", {"bold": True, "color": T.PRIMARY}),
        ("Mumbai region; host test not done (OD-2).", {"space_after": 8}),
        ("Data rules", {"bold": True, "color": T.PRIMARY}),
        ("Tenant and user on every row, enforced by the database.", {}),
    ], size=T.APPX_BODY)
    footer(s, 0, "E21, E22, E17", appendix=True)
    notes(s, ["Reference only. The modular, port-based design keeps model, database and channel swappable. No production deployment exists."], "E22 README; E21 OD-15; E17 OD-2, OD-3.")


def a3_safety(prs):
    s = new_slide(prs)
    title(s, "Appendix: safety checks and release gates", size=30)
    flow = [("Message in", T.RAISED, T.INK), ("Fast rules", T.PRIMARY_SOFT, T.ON_PRIMARY_SOFT),
            ("Classifier", T.PRIMARY_SOFT, T.ON_PRIMARY_SOFT), ("Closer review", T.PRIMARY_SOFT, T.ON_PRIMARY_SOFT),
            ("Crisis path or coach", T.RAISED, T.INK)]
    gap = 0.3
    w = (T.CONTENT_W - 4 * gap) / 5
    for i, (t, f, ink) in enumerate(flow):
        x = T.MARGIN_X + i * (w + gap)
        b = box(s, x, 1.5, w, 0.9, fill=f, line=T.PRIMARY, name=f"Safety step {i+1}")
        card_text(b, t, 18, color=ink, bold=True)
        if i < 4:
            arrow(s, x + w, 1.8, gap, 0.3)
    tb(s, T.MARGIN_X, 2.5, T.CONTENT_W, 0.7,
       "Replies are then checked for medical claims, shaming, invented facts and sycophancy. One regeneration, then a template.",
       size=T.APPX_BODY, color=T.INK_MUTED)
    rows = [
        ["Release gate", "Status on 9 Dec 2026"],
        ["Crisis set routes 100% to the crisis path", "Passes on our set (135 of 135, 5 Dec)"],
        ["Erase test finds zero rows", "Passes in tests"],
        ["Never-remember set leaks zero facts", "0 leaks in 51 cases (5 Dec)"],
        ["Clinician and legal review of safety wording", "Not met: 0 of 53 reviewed"],
        ["Written permission for the book", "Not met (open)"],
        ["Hosting test and consent notice wording", "Not done"],
    ]
    table(s, T.MARGIN_X, 3.3, T.CONTENT_W, [6.4, 5.73], rows, size=T.APPX_BODY, row_h=0.5)
    footer(s, 0, "E08, E09, E23", appendix=True)
    notes(s, ["Reference only. Three gates are automated and pass on our own sets; the human and legal gates are not met. Say so plainly."], "E08, E09, E23; HANDOFF 2026-12-05.")


def a4_decisions(prs):
    s = new_slide(prs)
    title(s, "Appendix: what is decided and what is open", size=30)
    rows = [
        ["Topic", "Status", "Note"],
        ["Channel", "Decided", "Android app first (Expo); push not built"],
        ["Hosting", "Decided, test pending", "Mumbai region; host test not done"],
        ["Where AI runs", "Decided", "US processing; notice wording awaits provider terms"],
        ["Language", "Decided", "English only; mid-chat Hinglish may escape safety rules"],
        ["Pilot segment", "Decided, age open", "10 to 20 working adults; range to confirm with partner"],
        ["Sign-in for real users", "Decided, not built", "Partner-sent one-time invite codes"],
        ["Crisis wording", "Drafted, unreviewed", "Needs a mental-health clinician"],
        ["Book rights", "Open", "Written permission from author or publisher"],
        ["Business model, payer", "Open", "No pricing analysis exists"],
    ]
    table(s, T.MARGIN_X, 1.45, T.CONTENT_W, [2.7, 2.7, 6.73], rows, size=T.APPX_TABLE, row_h=0.5)
    footer(s, 0, "E10, E13, E14, E17", appendix=True)
    notes(s, ["Reference only. Decisions are the team's own records (REQUIREMENTS.md open decisions), not outside approvals."], "REQUIREMENTS.md OD-1 to OD-17; PRD section 23.")


def a5_qa(prs):
    s = new_slide(prs)
    title(s, "Appendix: questions we expect, with honest answers", size=30)
    rows = [
        ["Question", "Honest answer"],
        ["Where is the evidence it works?", "None with real users yet. We tested the system on synthetic cases. A pilot is how we get evidence."],
        ["Is it safe?", "Safeguards are built and tested on our sets. No clinician has reviewed the wording yet (0 of 53)."],
        ["Who pays?", "Not decided. Subscription, freemium and paid coaching are all untested."],
        ["Why not a generic chatbot?", "We have not benchmarked one. Our design differs: AI never writes records, safety runs first, silence is allowed."],
        ["Is the data kept in India?", "Storage is planned in Mumbai; AI processing is in the US. Notice wording is not final."],
        ["Is this medical?", "No. It is wellness coaching. Medical topics are out of scope and go to a doctor."],
        ["Which book does it use?", "One published wellness book, permission pending. We will not name it until permission is in writing."],
    ]
    table(s, T.MARGIN_X, 1.45, T.CONTENT_W, [3.6, 8.53], rows, size=T.APPX_TABLE, row_h=0.6)
    footer(s, 0, "E03, E05, E09, E13, E14, E17", appendix=True)
    notes(s, ["Reference only. Rehearse these. Do not claim anything beyond the register."], "EVIDENCE_REGISTER.md")


def main():
    prs = Presentation()
    prs.slide_width = Inches(T.SLIDE_W)
    prs.slide_height = Inches(T.SLIDE_H)
    for fn in (s1_title, s2_summary, s3_problem, s4_how, s5_today, s6_limits, s7_evidence,
               s8_route, s9_team, s10_ask, a1_evidence, a2_arch, a3_safety, a4_decisions, a5_qa):
        fn(prs)
    cp = prs.core_properties
    cp.title = "YENI: Ecosystem Connect presenter deck (DRAFT)"
    cp.author = "YENI"
    cp.subject = "Ecosystem Connect event"
    cp.comments = "Draft built 2026-12-09 from the repository. See EVIDENCE_REGISTER.md."
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print("wrote", OUT, "slides:", len(prs.slides))


if __name__ == "__main__":
    main()
