"""Build the leave-behind: editable Markdown + PDF (A4, two pages) from one content structure.

Run: python build_leavebehind.py   (needs Microsoft Edge for the PDF step)
Evidence IDs refer to ../EVIDENCE_REGISTER.md.
"""
import html
import subprocess
from pathlib import Path

import theme as T

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
RENDER = OUT / "render"
MD = OUT / f"{T.OUT_BASE}_LeaveBehind.md"
HTML = RENDER / "leavebehind.html"
PDF = OUT / f"{T.OUT_BASE}_LeaveBehind.pdf"
LOGO = (HERE / T.LOGO).resolve()
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

TITLE = "Yeni: the AI habit coach built to leave you alone"
SUB = (f"Leave-behind for {T.EVENT}, IIT Madras Research Park, Chennai, 13 Dec 2026. DRAFT v4, 10 Dec 2026. "
       "Prototype stage: no real users yet. Sections follow the organiser's pitch format.")

TEAM_LINE = "; ".join(f"{p['name']}, {p['role']}" for p in T.TEAM)

# Each block: ("h", text) | ("h2", text: new page) | ("p", text) | ("ul", [items]) | ("table", [header, rows...]) | ("ask", text)
BLOCKS = [
    ("h", "Yeni in one line"),
    ("p", "Most apps want more of your time. Yeni is an AI habit coach for working adults, built to leave you alone. "
          "Sector: AI for consumer wellness, India first. It is wellness coaching, not treatment. [E01]"),
    ("h", "The problem (our observation and belief, not research)"),
    ("p", "People know what to do to sleep better, move more or keep a routine. Following through is the hard part. "
          "Most apps are built to keep you on your phone, and most trackers just report a number. Little coaches you as a person "
          "and then gets out of the way. We have no interviews or user data yet; this is the belief the pilot tests. [E11, E26]"),
    ("h", "The solution"),
    ("ul", [
        "You set a goal. Yeni suggests one small step that fits your day. Nothing changes until you accept. [E07]",
        "Short nudges follow rules: quiet hours, at most 3 a day, none right after a chat. Silence is a deliberate, logged decision. [E18]",
        "For working adults in India (age 22 to 45, to confirm), offered through one wellness partner. [E10]",
    ]),
    ("h", "Why now"),
    ("ul", [
        "AI can now hold a natural coaching conversation, and small, fast models make it practical every day. We put rules around them. [E21]",
        "India's Digital Personal Data Protection Act, 2023 and its Rules are phasing in: consent and the right to erase become duties. "
        "Yeni has both built in and tested; not legally reviewed yet. [E16, E28]",
    ]),
    ("h", "Technology and what makes it different"),
    ("ul", [
        "Code decides when to speak. The AI only writes the words. A safety screen runs first on every message; a crisis stops coaching, "
        "shows crisis services and pauses nudges. [E07, E08]",
        "Memory holds short facts the user can see, edit and delete. Medicine, fasting, supplements and test results are out of scope. [E15, E16]",
        "On 5 Dec 2026 our real-model checks passed on our own synthetic sets: crisis routing 135 of 135, memory leaks 0 of 51, "
        "erase leaves 0 rows. They show the system follows its rules, not that it helps people. [E03]",
        "Technology readiness: TRL 4, our own estimate. IP: our own code (rules engine, safety pipeline, test sets); no patent filed. [E29]",
    ]),
    ("h", "Market and alternatives"),
    ("p", "Target: working adults building wellness habits. Beachhead: India, through one wellness partner, starting with a 10 to 20 person pilot. "
          "People use general AI chatbots, habit-tracker apps, wearables and human coaches today. We have not benchmarked against them and "
          "do not claim to be better; Yeni is built differently (rules in charge, safety first, silence by design, erasable data). "
          "We have no sourced market-size figure yet, so none is shown. [E10, E13, E30]"),
    ("h2", "Current stage and traction"),
    ("table", [
        ["State", "What", "Evidence"],
        ["Built and tested (our own automated checks, synthetic data)", "Goals and habits, safety-first chat, consent and erase, rules-based nudges, editable memory; 2,000+ automated tests", "E02, E03"],
        ["Prototype (developers only)", "Android app with three screens; expert-knowledge pipeline from one published wellness book, builder only (permission pending)", "E06, E14"],
        ["Not yet", "Real users, pilots, LOIs, revenue. No clinician has reviewed our safety wording yet (0 of 53 tracked items)", "E05, E09"],
        ["Funding", "No outside funding raised. Founder-funded to date", "E31"],
    ]),
    ("h", "What's next (in order; no dates set)"),
    ("ul", [
        "Clinician and legal review of the safety wording, then a developer pre-pilot. [E09, E23]",
        "A pilot with 10 to 20 working adults through one wellness partner, with stored data planned for Mumbai (chat messages are processed "
        "by the AI provider in the United States). [E10, E17]",
        "Decide who pays from what the pilot shows. [E13]",
        "Vision, not built: experts share routines and Yeni designs one around each person; later, a companion device. [E14, E26]",
    ]),
    ("h", "Financials"),
    ("p", "Pre-revenue. No projection is shown because there is no pricing or cost data yet. The pilot tests who pays (the person, the employer "
          "or the wellness partner) and the model (subscription, freemium or paid coaching), and measures AI cost per user. [E13, E31]"),
    ("ask", "Our ask: technology partners, industry partners, a wellness partner for our pilot, a clinical advisor and an incubator."),
    ("p", "Later we will also need a doctor to review content, the partner's nutritionist and data-protection counsel. [E20]"),
    ("p", "Questions we would value your view on:"),
    ("ul", [
        "Is follow-through, not advice, the real gap for the people you know?",
        "What would you need to see before offering an AI coach to employees or members?",
        "Who would pay if a pilot worked: the person, the employer or the wellness partner?",
    ]),
    ("p", f"Team: {TEAM_LINE}. Contact: {T.CONTACT.replace('   |   ', ', ')}. [Placeholders until confirmed.]"),
]


def md():
    L = [f"# {TITLE}", "", f"*{SUB}*", ""]
    for kind, v in BLOCKS:
        if kind in ("h", "h2"):
            L += [f"## {v}", ""]
        elif kind in ("p", "ask"):
            L += [f"**{v}**" if kind == "ask" else v, ""]
        elif kind == "ul":
            L += [f"- {i}" for i in v] + [""]
        elif kind == "table":
            L.append("| " + " | ".join(v[0]) + " |")
            L.append("| " + " | ".join("---" for _ in v[0]) + " |")
            L += ["| " + " | ".join(r) + " |" for r in v[1:]]
            L.append("")
    L += ["---", "Evidence IDs in square brackets refer to EVIDENCE_REGISTER.md. Generated by source/build_leavebehind.py.", ""]
    return "\n".join(L)


def page():
    e = html.escape
    parts = []
    for kind, v in BLOCKS:
        if kind == "h":
            parts.append(f"<h2>{e(v)}</h2>")
        elif kind == "h2":
            parts.append(f"<h2 style='break-before: page; margin-top: 0'>{e(v)}</h2>")
        elif kind == "p":
            parts.append(f"<p>{e(v)}</p>")
        elif kind == "ask":
            parts.append(f'<p class="ask">{e(v)}</p>')
        elif kind == "ul":
            parts.append("<ul>" + "".join(f"<li>{e(i)}</li>" for i in v) + "</ul>")
        elif kind == "table":
            head = "".join(f"<th>{e(c)}</th>" for c in v[0])
            rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in v[1:])
            parts.append(f"<table><tr>{head}</tr>{rows}</table>")
    css = f"""
    @page {{ size: A4; margin: 13mm 15mm 14mm 15mm; }}
    body {{ font-family: '{T.FONT}', Arial, sans-serif; font-size: 10pt; line-height: 1.32; color: #{T.INK}; margin: 0; }}
    header {{ display: flex; align-items: center; gap: 16px; border-bottom: 2px solid #{T.PRIMARY}; padding-bottom: 6px; margin-bottom: 4px; }}
    header img {{ height: 34px; }}
    h1 {{ font-size: 16pt; margin: 0; color: #{T.INK}; }}
    .sub {{ font-size: 9pt; color: #{T.INK_MUTED}; margin: 3px 0 2px 0; }}
    h2 {{ font-size: 11.5pt; color: #{T.PRIMARY}; margin: 9px 0 2px 0; }}
    p {{ margin: 2px 0 3px 0; }}
    ul {{ margin: 2px 0 3px 0; padding-left: 17px; }}
    li {{ margin-bottom: 1.5px; }}
    table {{ border-collapse: collapse; width: 100%; margin: 3px 0; font-size: 9.5pt; }}
    th {{ background: #{T.PRIMARY}; color: #fff; text-align: left; padding: 3px 6px; }}
    td {{ border-bottom: 1px solid #{T.LINE}; padding: 3px 6px; vertical-align: top; }}
    td:first-child {{ font-weight: bold; width: 26%; }}
    .ask {{ background: #{T.PRIMARY_SOFT}; border: 1px solid #{T.PRIMARY}; border-radius: 6px; padding: 6px 9px;
            font-weight: bold; color: #{T.ON_PRIMARY_SOFT}; margin: 8px 0 3px 0; }}
    footer {{ font-size: 8.5pt; color: #{T.INK_MUTED}; margin-top: 8px; }}
    """
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{e(TITLE)}</title><style>{css}</style></head><body>"
            f"<header><img src='{LOGO.as_uri()}' alt='YENI logo'><h1>{e(TITLE)}</h1></header>"
            f"<div class='sub'>{e(SUB)}</div>" + "".join(parts) +
            "<footer>Evidence IDs in square brackets refer to EVIDENCE_REGISTER.md. Draft: names, roles, contact and event details to be confirmed.</footer>"
            "</body></html>")


def main():
    RENDER.mkdir(parents=True, exist_ok=True)
    MD.write_text(md(), encoding="utf-8")
    HTML.write_text(page(), encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF}", HTML.as_uri()], check=True, timeout=120)
    print("wrote", MD, PDF)


if __name__ == "__main__":
    main()
