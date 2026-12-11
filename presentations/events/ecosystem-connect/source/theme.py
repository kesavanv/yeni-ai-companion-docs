"""Theme tokens for YENI presentations. Change brand values here, then rebuild.

Colours come from Docs/design/canvas/ds/yeni/tokens.json (light theme).
Sizes and spacing are presentation adaptations (see YENI_BRAND_GUIDELINES.md).
"""

# --- Font -------------------------------------------------------------
# Brand font is Mukta. It is not installed on the build machine, so a font
# that ships with Office is used. To switch: install Mukta, set FONT = "Mukta".
FONT = "Calibri"

# --- Colour (hex without #) ------------------------------------------
SURFACE = "F7F8F3"
RAISED = "FFFFFF"
SUNKEN = "EAEEE5"
INK = "12303D"
INK_MUTED = "4D626C"
LINE = "D5DCD6"
LINE_STRONG = "7D8F96"
PRIMARY = "05668D"
PRIMARY_SOFT = "DCEDF3"
ON_PRIMARY_SOFT = "044E6C"
ON_PRIMARY = "FFFFFF"
GROWTH = "466B1F"
GROWTH_SOFT = "E6EFD8"
ON_GROWTH_SOFT = "3B5C18"
ON_GROWTH = "FFFFFF"

# --- Slide geometry (inches) -----------------------------------------
SLIDE_W = 13.333
SLIDE_H = 7.5
MARGIN_X = 0.6
MARGIN_TOP = 0.45
MARGIN_BOTTOM = 0.5
GAP = 0.2
GAP_GROUP = 0.35
CONTENT_W = SLIDE_W - 2 * MARGIN_X

# --- Type scale (pt) -------------------------------------------------
TITLE = 32
BODY = 24
LABEL = 20          # diagram and card labels (floor 18)
FOOTER = 12
APPX_BODY = 16
APPX_TABLE = 14

# --- Status vocabulary (text label always accompanies colour) --------
STATUS = {
    "built":   {"label": "BUILT AND TESTED", "fill": GROWTH_SOFT, "ink": ON_GROWTH_SOFT, "edge": GROWTH},
    "proto":   {"label": "PROTOTYPE",        "fill": PRIMARY_SOFT, "ink": ON_PRIMARY_SOFT, "edge": PRIMARY},
    "planned": {"label": "PLANNED",          "fill": SUNKEN,       "ink": INK,            "edge": LINE_STRONG},
    "hyp":     {"label": "HYPOTHESIS",       "fill": SUNKEN,       "ink": INK,            "edge": LINE_STRONG},
}

LOGO = "../../../assets/yeni-logo.png"  # relative to source/

# Small corner tag on every slide while blocking items are open (rule 42).
# Set to "" once the QA report has no blocking items.
STATUS_LINE = "DRAFT"

# --- Event ----------------------------------------------------------
EVENT = "Ignite Innovation 2026"
OUT_BASE = "YENI_Ignite_Innovation_2026"   # output file name prefix

# --- Team and contact (slide 11, leave-behind) -----------------------
# Placeholders until each person confirms their details and permission to be
# named (rule 27, E19). One dict per person; two to four people fit slide 11.
TEAM = [
    {"name": "[Name]", "role": "[Role]", "experience": "[Relevant experience]", "credential": "[One key achievement or credential]"},
    {"name": "[Name]", "role": "[Role]", "experience": "[Relevant experience]", "credential": "[One key achievement or credential]"},
]
CONTACT = "[Presenter name]   |   [verified email or phone]"

# --- Product visual (slide 3) ----------------------------------------
# If this file exists it replaces the labelled illustration (rule 35).
# SCREENSHOT_KIND: "design" for a design-canvas screen (labelled APP DESIGN),
# "real" for a screenshot of the running app (labelled REAL SCREENSHOT).
SCREENSHOT = "../../../assets/app-screen.png"
SCREENSHOT_KIND = "design"
SCREENSHOT_LABEL = "Yeni app design, Dec 2026"
