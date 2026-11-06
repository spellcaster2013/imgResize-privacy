#!/usr/bin/env python3
"""Generates res/raw/watchface.xml (Watch Face Format v2) and a preview SVG
from one layout description. Canvas is 450x450 (scales to 438px on Watch8 Classic)."""
import math, sys, pathlib

C = 225
TXT, DIM, RED, GRN, ORG = "#f2f2f2", "#8a8d92", "#e8231f", "#2ee08a", "#f58a3c"
PANEL, EDGE = "#14161a", "#3b3e44"

xml, svg = [], []          # active-mode layers
amb_xml, amb_svg = [], []  # always-on layers (kept visible in ambient)

def pt(r, a):  # angle 0 = 12 o'clock, clockwise
    return C + r * math.sin(math.radians(a)), C - r * math.cos(math.radians(a))

def rrect(x, y, w, h, rad, fill=None, stroke=None, sw=2, alpha=None):
    f = f'<Fill color="{fill}"/>' if fill else ""
    s = f'<Stroke thickness="{sw}" color="{stroke}"/>' if stroke else ""
    t = f'<Transform target="alpha" value="{alpha}"/>' if alpha else ""
    xml.append(f'<PartDraw x="{x}" y="{y}" width="{w}" height="{h}">{t}'
               f'<RoundRectangle x="0" y="0" width="{w}" height="{h}" cornerRadiusX="{rad}" cornerRadiusY="{rad}">{f}{s}</RoundRectangle></PartDraw>')
    op = ' opacity="0"' if alpha else ""
    if alpha:  # preview shows the segment for month 11 only
        op = "" if alpha.startswith("[MONTH]==11") else ' opacity="0"'
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill or "none"}"'
               f' stroke="{stroke or "none"}" stroke-width="{sw}"{op}/>')

def arc(r, a0, a1, th, color, dash=None, end_expr=None):
    d = f' dashIntervals="{dash[0]} {dash[1]}" dashPhase="0"' if dash else ""
    t = f'<Transform target="endAngle" value="{end_expr}"/>' if end_expr else ""
    xml.append(f'<PartDraw x="0" y="0" width="450" height="450"><Arc centerX="{C}" centerY="{C}" width="{2*r}" height="{2*r}" '
               f'startAngle="{a0}" endAngle="{a1}" direction="CLOCKWISE">{t}<Stroke thickness="{th}" color="{color}" cap="BUTT"{d}/></Arc></PartDraw>')
    x0, y0 = pt(r, a0); x1, y1 = pt(r, a1)
    da = f' stroke-dasharray="{dash[0]} {dash[1]}"' if dash else ""
    svg.append(f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if a1-a0>180 else 0} 1 {x1:.1f} {y1:.1f}" fill="none" '
               f'stroke="{color}" stroke-width="{th}"{da}/>')

def needle(r0, r1, base, expr, preview_angle, color=RED, th=5):
    xml.append(f'<PartDraw x="0" y="0" width="450" height="450" pivotX="0.5" pivotY="0.5">'
               f'<Transform target="angle" value="{expr}"/>'
               f'<Line startX="{C}" startY="{C-r1}" endX="{C}" endY="{C-r0}"><Stroke thickness="{th}" color="{color}" cap="ROUND"/></Line></PartDraw>')
    x0, y0 = pt(r0, preview_angle); x1, y1 = pt(r1, preview_angle)
    svg.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{th}" stroke-linecap="round"/>')

def text(x, y, w, h, size, color, prev, align="CENTER", expr=None, fmt=None, hour12=False, to=None, weight="NORMAL"):
    font = f'<Font family="SYNC_TO_DEVICE" size="{size}" color="{color}" weight="{weight}"'
    if fmt:
        body = (f'<TimeText format="{fmt}" hour12="{str(hour12).lower()}" align="{align}">{font}/></TimeText>')
    else:
        body = f'<Text align="{align}" ellipsis="TRUE">{font}><Template>{expr}</Template></Font></Text>'
    (to or xml).append(f'<PartText x="{x}" y="{y}" width="{w}" height="{h}">{body}</PartText>')
    anchor = {"CENTER": "middle", "START": "start", "END": "end"}[align]
    tx = {"CENTER": x + w / 2, "START": x, "END": x + w}[align]
    (amb_svg if to is amb_xml else svg).append(
        f'<text x="{tx}" y="{y + h/2 + size*0.36:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{"600" if weight!="NORMAL" else "400"}">{prev}</text>')

def complication(slot, name, types, default, dtype, x, y, w, h, size, prev, align="CENTER", color=TXT):
    xml.append(f'<ComplicationSlot slotId="{slot}" name="{name}" supportedTypes="{types}" x="{x}" y="{y}" width="{w}" height="{h}">'
               f'<DefaultProviderPolicy defaultSystemProvider="{default}" defaultSystemProviderType="{dtype}"/>'
               f'<BoundingBox x="0" y="0" width="{w}" height="{h}"/>'
               f'<Complication type="{dtype}"><PartText x="0" y="0" width="{w}" height="{h}"><Text align="{align}" ellipsis="TRUE">'
               f'<Font family="SYNC_TO_DEVICE" size="{size}" color="{color}"><Template>%s<Parameter expression="[COMPLICATION.TEXT]"/></Template></Font></Text></PartText></Complication></ComplicationSlot>')
    anchor = {"CENTER": "middle", "START": "start", "END": "end"}[align]
    tx = {"CENTER": x + w / 2, "START": x, "END": x + w}[align]
    svg.append(f'<text x="{tx}" y="{y + h/2 + size*0.36:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{prev}</text>')

# ---------------- layout ----------------
arc(222, 0, 360, 5, "#23262b")                                   # bezel ring

# gauges (top: battery, bottom: step goal)
TOP0, TOPSPAN, BOT0, BOTSPAN = 295, 55, 192, 40
for r, a0, span in ((190, TOP0, TOPSPAN), (190, BOT0, BOTSPAN)):
    arc(r, a0, a0 + span, 8, "#24272c")
arc(190, TOP0, TOP0 + 41, 8, "#7d1a18", end_expr=f"{TOP0}+[BATTERY_PERCENT]*{TOPSPAN/100}")
arc(190, BOT0, BOT0 + 30, 8, "#7d1a18", end_expr=f"{BOT0}+clamp([STEP_COUNT]/[STEP_GOAL],0,1)*{BOTSPAN}")
arc(208, TOP0, TOP0 + TOPSPAN, 8, "#5a5d63", dash=(2, TOPSPAN*math.pi*208/180/10 - 2))
arc(208, BOT0, BOT0 + BOTSPAN, 8, "#5a5d63", dash=(2, BOTSPAN*math.pi*208/180/8 - 2))
needle(178, 207, TOP0, f"{TOP0}+[BATTERY_PERCENT]*{TOPSPAN/100}", TOP0 + 0.75 * TOPSPAN)
needle(178, 207, BOT0, f"{BOT0}+clamp([STEP_COUNT]/[STEP_GOAL],0,1)*{BOTSPAN}", BOT0 + 0.66 * BOTSPAN)
for i in range(5):
    x, y = pt(160, TOP0 + i * TOPSPAN / 4)
    text(round(x-16), round(y-8), 32, 16, 13, DIM, str(i * 25), to=None, expr=str(i * 25))
for i in range(5):
    x, y = pt(172, BOT0 + i * BOTSPAN / 4)
    text(round(x-16), round(y-8), 32, 16, 13, DIM, str(i * 25), expr=str(i * 25))
text(112, 112, 60, 18, 14, DIM, "PWR", expr="PWR")
text(130, 328, 60, 18, 14, DIM, "GOAL", expr="GOAL")

# event banner (complication)
rrect(28, 176, 394, 36, 18, PANEL, EDGE)
complication(0, "Banner", "LONG_TEXT SHORT_TEXT", "NEXT_EVENT", "LONG_TEXT", 48, 178, 354, 32, 22, "12:00PM: BIRTHDAY")

# main band
rrect(8, 218, 434, 72, 36, "#0c0d0f", EDGE, 3)
rrect(112, 228, 2, 52, 1, "#2c2f34")
rrect(338, 228, 2, 52, 1, "#2c2f34")

# top-right panel
rrect(238, 70, 150, 100, 16, PANEL, EDGE)
text(246, 74, 30, 30, 20, ORG, "⚡", expr="⚡")
text(276, 74, 100, 30, 26, TXT, "59", align="END", expr='%d<Parameter expression="[BATTERY_PERCENT]"/>')
text(246, 104, 30, 30, 20, "#9a9da3", "♥", expr="♥")
text(276, 104, 100, 30, 26, TXT, "85", align="END", expr='%d<Parameter expression="[HEART_RATE]"/>')
complication(1, "Weather", "SHORT_TEXT", "UNREAD_NOTIFICATION_COUNT", "SHORT_TEXT", 250, 136, 130, 30, 24, "25°", align="END")

# bottom-right panel
rrect(238, 328, 126, 74, 16, PANEL, EDGE)
complication(2, "Sunset", "SHORT_TEXT", "SUNRISE_SUNSET", "SHORT_TEXT", 244, 332, 116, 32, 22, "6:48PM", align="END", color=ORG)
text(246, 366, 30, 30, 16, "#9a9da3", "STEPS", align="START", expr="STEPS")
text(268, 366, 90, 30, 26, TXT, "6375", align="END", expr='%d<Parameter expression="[STEP_COUNT]"/>')

# month bar
text(26, 300, 44, 20, 14, DIM, "MTH", align="START", expr="MTH")
x0, step = 78, 27
for m in range(1, 13):
    cx = x0 + (m - 1) * step
    rrect(cx - 10, 298, 20, 4, 2, "#3b3e44")
    rrect(cx - 10, 298, 20, 4, 2, RED, alpha=f"[MONTH]=={m} ? 255 : 0")
    text(cx - 12, 304, 24, 18, 13, TXT, str(m), expr=str(m))

# ---- always-on (ambient-safe) layer ----
text(14, 224, 94, 30, 26, TXT, "WED", fmt="EEE", to=amb_xml)
text(14, 250, 94, 40, 36, TXT, "28", fmt="d", to=amb_xml, weight="BOLD")
text(114, 214, 224, 80, 82, TXT, "10:08", fmt="h:mm", hour12=True, to=amb_xml)

# seconds + AM/PM (active only)
text(342, 224, 90, 36, 34, TXT, "32", fmt="ss")
rrect(364, 258, 52, 22, 5, None, "#6d7076", 2)
text(364, 258, 52, 22, 15, TXT, "AM", fmt="a")

# ---------------- output ----------------
out = pathlib.Path(sys.argv[1])
res = out / "app/src/main/res/raw/watchface.xml"
doc = ('<?xml version="1.0" encoding="utf-8"?>\n'
       '<WatchFace width="450" height="450" clipShape="CIRCLE">\n'
       '  <Metadata key="CLOCK_TYPE" value="DIGITAL"/>\n'
       '  <Metadata key="PREVIEW_TIME" value="10:08:32"/>\n'
       '  <Scene backgroundColor="#000000">\n'
       '    <Group name="active" x="0" y="0" width="450" height="450">\n'
       '      <Variant mode="AMBIENT" target="alpha" value="0"/>\n      ' + "\n      ".join(xml) +
       '\n    </Group>\n    ' + "\n    ".join(amb_xml) + '\n  </Scene>\n</WatchFace>\n')
res.write_text(doc)
(out / "tools/preview.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" width="450" height="450" viewBox="0 0 450 450" font-family="Roboto,Arial,sans-serif">'
    '<rect width="450" height="450" fill="#000"/><clipPath id="c"><circle cx="225" cy="225" r="225"/></clipPath><g clip-path="url(#c)">'
    + "".join(svg) + "".join(amb_svg) + '</g></svg>')
print("ok", len(doc))
