"""Automated checks on the built PPTX: type floors, notes, word counts, contrast, tokens. Prints a report."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
import hashlib, re
import theme as T

HERE = Path(__file__).resolve().parent
import sys
prs = Presentation(sys.argv[1] if len(sys.argv) > 1 else str(HERE.parent / "output" / "YENI_Ignite_Innovation_2026_Deck.pptx"))

def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def ratio(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)

print("== Contrast (WCAG) ==")
for name,fg,bg in [("ink/surface",T.INK,T.SURFACE),("ink/raised",T.INK,T.RAISED),("muted/surface",T.INK_MUTED,T.SURFACE),
    ("on-primary/primary",T.ON_PRIMARY,T.PRIMARY),("on-primary-soft/primary-soft",T.ON_PRIMARY_SOFT,T.PRIMARY_SOFT),
    ("on-growth-soft/growth-soft",T.ON_GROWTH_SOFT,T.GROWTH_SOFT),("on-growth/growth",T.ON_GROWTH,T.GROWTH),
    ("surface/ink (slide 1)",T.SURFACE,T.INK),("primary-soft/ink (slide 1)",T.PRIMARY_SOFT,T.INK),("line/ink (slide 1)",T.LINE,T.INK),
    ("ink/sunken",T.INK,T.SUNKEN),("primary/surface",T.PRIMARY,T.SURFACE),("growth/surface",T.GROWTH,T.SURFACE)]:
    print(f"{name:32s} {ratio(fg,bg):5.1f}:1")

print("\n== Per slide: min font pt, word count of non-footer text, notes lines ==")
for i,s in enumerate(prs.slides,1):
    sizes=[];words=0
    for sh in s.shapes:
        frames=[]
        if sh.has_text_frame: frames.append(sh.text_frame)
        if getattr(sh,'has_table',False) and sh.has_table:
            for r in sh.table.rows:
                for c in r.cells: frames.append(c.text_frame)
        for tf in frames:
            for p in tf.paragraphs:
                for r in p.runs:
                    if r.font.size: sizes.append((r.font.size.pt,sh.name,r.text[:30]))
                    if not sh.name.startswith("Footer"): words+=len(r.text.split())
    body=[x for x in sizes if not x[1].startswith("Footer")]
    mn=min(body) if body else None
    notes=s.notes_slide.notes_text_frame.text.strip().splitlines() if s.has_notes_slide else []
    nl=len([l for l in notes if l.strip() and not l.startswith("Sources:")])
    print(f"slide {i:2d}: min {mn[0] if mn else '-':>4} ({mn[1] if mn else ''}) words {words:3d} notes lines {nl}")
    # all fonts
fonts=set()
for s in prs.slides:
    for sh in s.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs: fonts.add(r.font.name)
print("\nfonts used:",fonts)
print("logo sha256:",hashlib.sha256((HERE/T.LOGO).read_bytes()).hexdigest())
print("expected   :","24bf13a5f9b28ed89ee177a996f8190b73759918bab4629240f75dbdd06b85c4","(hash of Docs/design/canvas/assets/yeni-logo.png in the code repo)")
