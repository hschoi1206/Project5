import sys
RED, GREEN, KRAFT, INK, CREAM = "#B3243A", "#2F5D3A", "#EAD7B7", "#3B2B2B", "#FFF7EE"
W, H = 100, 75
ML, MT = (210 - W)/2, 30
GAP = 14       # 라벨 사이 간격 (각자 재단)
T1, T2 = "사장님의 든든한", "2027년을 위하여"
SUB1, SUB2 = "경발협 위원 10인이 직접 Pick한", "직장인 생존템"

def heart(x, y, s, c, o=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0,2.6 c0-2.6 3.8-3.6 5-1.2 c1.2-2.4 5-1.4 5,1.2 c0,3.2-5,6.2-5,6.2 s-5-3-5-6.2z" fill="{c}" opacity="{o}"/>'
def star(x, y, s, c):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0,-2.3 l0.7,1.6 1.6,0.7 -1.6,0.7 -0.7,1.6 -0.7,-1.6 -1.6,-0.7 1.6,-0.7z" fill="{c}"/>'

def bubble():
    return f'''<svg viewBox="0 0 {W} {H}" class="art">
  <path d="M22,5 H78 A17,17 0 0 1 95,22 V35 A17,17 0 0 1 78,52 H40 L22,62 L29,52 H22 A17,17 0 0 1 5,35 V22 A17,17 0 0 1 22,5 Z"
        fill="{CREAM}" stroke="{RED}" stroke-width="0.8" stroke-linejoin="round"/>
  {star(90,7,1.1,GREEN)}{star(12,64,0.9,GREEN)}{heart(88,62,0.5,RED)}{heart(83,64.5,0.32,RED,.55)}
</svg>
<div class="txt" style="left:5mm;top:5mm;width:90mm;height:47mm;align-items:center;justify-content:center;text-align:center">
  <span class="t">{T1}</span><span class="t">{T2}</span></div>
<div class="txt" style="left:35mm;top:55mm;width:50mm;height:14mm;justify-content:center">
  <span class="s" style="color:{RED}">{SUB1}</span><span class="s">{SUB2}</span></div>'''

def tag():
    sprig = "".join(f'<line x1="{76+i*2.3}" y1="{14-i*1}" x2="{76+i*2.3+(1.7 if k else -1.7)}" y2="{14-i*1-2.8}" stroke="{GREEN}" stroke-width="0.6" stroke-linecap="round"/>' for i in range(6) for k in (0,1))
    path = "M17,6 H95 V69 H17 L5,57 V18 Z"
    inner = "M18.3,8.8 H92.2 V66.2 H18.3 L7.8,55.8 V19.2 Z"
    return f'''<svg viewBox="0 0 {W} {H}" class="art">
  <path d="{path}" fill="{KRAFT}"/>
  <path d="{inner}" fill="none" stroke="#fff" stroke-width="1.2"/>
  <path d="{inner}" fill="none" stroke="{RED}" stroke-width="1.2" stroke-dasharray="1.8 1.8"/>
  <circle cx="15" cy="37.5" r="2.6" fill="#fff" stroke="{INK}" stroke-width="0.35"/>
  <path d="M15,37.5 C10,30 6.5,22 4.5,12" fill="none" stroke="#fff" stroke-width="1.1"/>
  <path d="M15,37.5 C10,30 6.5,22 4.5,12" fill="none" stroke="{RED}" stroke-width="1.1" stroke-dasharray="1.3 1.3"/>
  <line x1="74.5" y1="15.3" x2="89" y2="8.8" stroke="{GREEN}" stroke-width="0.65" stroke-linecap="round"/>{sprig}
  <circle cx="74" cy="17.2" r="1.1" fill="#fff"/><circle cx="76.2" cy="18.1" r="0.9" fill="#fff"/>
</svg>
<div class="txt" style="left:24mm;top:15mm;width:66mm;height:47mm;justify-content:center">
  <span class="t">{T1}</span><span class="t" style="color:{GREEN}">{T2}</span>
  <span class="rule"></span>
  <span class="s" style="color:{RED}">{SUB1}</span><span class="s">{SUB2}</span></div>'''

def stamp():
    cx, cy, r = 78, 52, 14.5
    return f'''<svg viewBox="0 0 {W} {H}" class="art">
  <g transform="rotate(-14 {cx} {cy})" opacity=".92">
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="1.2"/>
    <circle cx="{cx}" cy="{cy}" r="{r-3}" fill="none" stroke="{RED}" stroke-width="0.35"/>
    <defs><path id="bT" d="M{cx-r+3},{cy} A{r-3},{r-3} 0 0 1 {cx+r-3},{cy}"/><path id="bB" d="M{cx-r+1.3},{cy} A{r-1.3},{r-1.3} 0 0 0 {cx+r-1.3},{cy}"/></defs>
    <text font-family="Fredoka" font-weight="600" font-size="2.3" fill="{RED}" letter-spacing=".3"><textPath href="#bT" startOffset="50%" text-anchor="middle" dy="-0.5">2027 SURVIVAL KIT</textPath></text>
    <text font-family="Fredoka" font-weight="600" font-size="2.3" fill="{RED}" letter-spacing=".3"><textPath href="#bB" startOffset="50%" text-anchor="middle">★ PICKED BY 10 ★</textPath></text>
    <text x="{cx}" y="{cy+2.8}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="7.6" fill="{RED}">PICK</text>
  </g>
</svg>
<div class="txt" style="left:9mm;top:9mm;width:82mm">
  <span class="t" style="font-size:9.4mm">{T1}</span><span class="t" style="font-size:9.4mm">{T2}</span></div>
<div class="txt" style="left:9mm;top:41mm;width:52mm;height:25mm;justify-content:center">
  <span class="rule" style="margin:0 0 2.2mm"></span>
  <span class="s" style="color:{RED}">{SUB1}</span><span class="s" style="color:{GREEN}">{SUB2}</span></div>'''

CONCEPTS = [("① 말풍선", bubble), ("② 선물 태그", tag), ("③ 도장", stamp)]

def build(font_links):
    cells, marks = [], []
    for i, (title, fn) in enumerate(CONCEPTS):
        y = MT + i*(H+GAP)
        cells.append(f'<div class="cap" style="top:{y-5.5}mm;left:{ML+3}mm">{title}</div><div class="label" style="left:{ML}mm;top:{y}mm">{fn()}</div>')
        for (x, yy) in [(ML, y), (ML+W, y), (ML, y+H), (ML+W, y+H)]:
            dx = -1 if x == ML else 1
            marks.append(f'<line x1="{x+dx*2}" y1="{yy}" x2="{x+dx*8}" y2="{yy}"/>')
        for x in (ML, ML+W):
            marks.append(f'<line x1="{x}" y1="{y-2}" x2="{x}" y2="{y-4.5}"/><line x1="{x}" y1="{y+H+2}" x2="{x}" y2="{y+H+4.5}"/>')
    ry = 18.5
    ruler = (f'<line x1="{ML}" y1="{ry}" x2="{ML+50}" y2="{ry}" class="ru"/><line x1="{ML}" y1="{ry-1.2}" x2="{ML}" y2="{ry+1.2}" class="ru"/>'
             f'<line x1="{ML+50}" y1="{ry-1.2}" x2="{ML+50}" y2="{ry+1.2}" class="ru"/>')
    css = f'''
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.sheet {{ position: relative; width: 210mm; height: 297mm; overflow: hidden; }}
.head {{ position: absolute; top: 9mm; left: 0; right: 0; text-align: center; font: 3mm "Jua", sans-serif; color: #9A9A9A; }}
.cap {{ position: absolute; font: 2.8mm "Jua", sans-serif; color: #9A9A9A; }}
.marks {{ position: absolute; inset: 0; width: 210mm; height: 297mm; }}
.marks line {{ stroke: #555; stroke-width: .2; }}
.marks line.ru {{ stroke: #777; stroke-width: .25; }}
.ruler-txt {{ position: absolute; top: {ry-1.6}mm; left: {ML+52}mm; font: 2.4mm "Jua", sans-serif; color: #9A9A9A; }}
.label {{ position: absolute; width: {W}mm; height: {H}mm; }}
.art {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.txt {{ position: absolute; display: flex; flex-direction: column; color: {INK}; font-family: "Jua", sans-serif; }}
.t {{ font-size: 8.6mm; line-height: 1.22; }}
.s {{ font-size: 3.9mm; line-height: 1.35; }}
.rule {{ display: block; width: 40mm; border-top: .35mm dashed {RED}; opacity: .5; margin: 2.6mm 0 2mm; }}
'''
    return (f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>상자 라벨 시안</title>{font_links}<style>{css}</style></head><body>'
            f'<section class="sheet"><div class="head">상자 라벨 시안 · 10×7.5cm · 인쇄 설정: 실제 크기(100%)</div>{"".join(cells)}'
            f'<svg class="marks" viewBox="0 0 210 297">{"".join(marks)}{ruler}</svg><div class="ruler-txt">← 5cm면 배율 정상</div></section></body></html>')

if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "local":
        base = "file:///tmp/claude-0/s/280013658624/scratchpad/fonts/node_modules/@fontsource"
        links = "".join(f'<link rel="stylesheet" href="{base}/{p}">' for p in ["jua/400.css", "fredoka/600.css", "fredoka/700.css"])
    else:
        links = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Jua&display=swap">'
    open(out, "w").write(build(links))
