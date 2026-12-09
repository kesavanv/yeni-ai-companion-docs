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

TITLE = "Yeni: an AI habit coach for small daily wellness habits"
SUB = (f"Leave-behind for {T.EVENT}, IIT Madras Research Park, Chennai, 13 Dec 2026. DRAFT v2, 10 Dec 2026. "
       "Prototype stage: no real users yet.")

# Each block: ("h", text) | ("p", text) | ("ul", [items]) | ("table", [header, rows...]) | ("ask", text)
BLOCKS = [
    ("h", "The idea"),
    ("p", "Yeni is a wellness coach for small daily habits such as sleep, movement and routine. It has a chat coach and a "
          "nudge engine that decides, by rules, when a short message is worth sending and when silence is better. "
          "It is wellness coaching, not treatment. India is the first market. [E01]"),
    ("h", "The problem we believe in (a hypothesis, not a finding)"),
    ("p", "Advice on sleep, movement and routine is easy to find. We believe keeping a small habit going for weeks is the "
          "hard part for working adults in India (age 22 to 45, to confirm). We have no interviews or user data yet. [E10, E11]"),
    ("h", "How it works"),
    ("ul", [
        "Code decides when to speak. The AI only writes the words. [E07]",
        "A safety screen runs first on every message. A crisis stops coaching, shows crisis services and pauses nudges. [E08]",
        "The AI can only propose a plan change. Code checks it, and it applies only if the user accepts. [E07]",
        "Memory holds short facts the user can see, edit and delete. Medicine, fasting, supplements and test results are out of scope. [E15, E16]",
    ]),
    ("h", "Where it stands today"),
    ("table", [
        ["State", "What", "Evidence"],
        ["Built and tested (our own automated checks, synthetic data)", "Goals and habits, safety-first chat, consent and erase, rules-based nudges, editable memory", "E02, E03"],
        ["Prototype (developers only)", "Android app with three screens; book knowledge in chat for the builder only", "E06, E14"],
        ["Planned", "Real-user channel with push, onboarding screening, weekly summary, India hosting, reviewed safety wording", "E09, E17"],
    ]),
    ("h", "What the evidence does and does not show"),
    ("ul", [
        "On 5 Dec 2026 our real-model checks passed on our own synthetic sets: crisis routing 135 of 135, memory leaks 0 of 51. They show the system follows its rules. They do not show it helps people. [E03]",
        "No real user has used Yeni. No clinician or doctor has reviewed our safety wording: 0 of 53 tracked items. [E05, E09]",
        "Test counts and results are the team's records and were not re-run for this document.",
    ]),
    ("h2", "Business logic to test (open)"),
    ("table", [
        ["Role", "Who", "Status"],
        ["End user", "Working adult", "Hypothesis"],
        ["Channel", "One wellness partner offering Yeni to its members", "Planned, none signed"],
        ["Payer", "Not decided; subscription, freemium and paid coaching are untested", "Unknown"],
        ["Reviewers", "Mental-health clinician, doctor, nutritionist, data-protection counsel", "Needed, none engaged"],
    ]),
    ("p", "No pricing, market-size or competitor analysis exists yet, so none is shown. [E13]"),
    ("h", "Next milestone"),
    ("p", "A reviewed, permitted first pilot: 10 to 20 working adults through one wellness partner, after expert review of the "
          "safety wording, written permission for the book content, and a hosting test. Stored data is planned for Mumbai; "
          "chat messages are processed by the AI provider in the United States. [E10, E17, E23]"),
    ("ask", "Our ask today: three introductions. A wellness partner for a small pilot, an incubator, and a clinical advisor."),
    ("p", "We will open pre-seed conversations once we have pilot results. We are not asking for an amount today. "
          "Later we will also need a doctor to review content, the partner's nutritionist and data-protection counsel. [E20]"),
    ("p", "Questions we would value your view on:"),
    ("ul", [
        "Is follow-through, not advice, the real gap for the people you know?",
        "What would you need to see before offering an AI coach to employees or members?",
        "Who would pay if a pilot worked: the person, the employer or the wellness partner?",
    ]),
    ("p", "Team: Kesavan Varatharajan (product build) and Mayilz (business analysis and planning). [Names and roles to confirm.] "
          "Contact: [presenter name and verified contact to be added before submission]."),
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
