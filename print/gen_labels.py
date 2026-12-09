import sys
NAMES = ["권정은","김재록","백승연","백현호","윤진호","이규호","이동원","임병석","조광기","최희성"]
RED, GREEN, KRAFT, INK, CREAM = "#B3243A", "#2F5D3A", "#EAD7B7", "#3B2B2B", "#FFF7EE"
W, H = 90, 55                # label mm
COLS, ROWS = 2, 5
ML, MT = (210 - W*COLS)/2, (297 - H*ROWS)/2   # 15, 11

def bubble(name):
    return f'''<svg viewBox="0 0 {W} {H}" class="art">
  <path d="M20,5 H70 A14,14 0 0 1 84,19 V27 A14,14 0 0 1 70,41 H33 L17,50.5 L23,41 H20 A14,14 0 0 1 6,27 V19 A14,14 0 0 1 20,5 Z"
        fill="{CREAM}" stroke="{RED}" stroke-width="0.7" stroke-linejoin="round"/>
  <path d="M77,47.2 c0-1.3 1.9-1.9 2.6-0.6 c0.7-1.3 2.6-0.7 2.6,0.6 c0,1.6-2.6,3.1-2.6,3.1 s-2.6-1.5-2.6-3.1z" fill="{RED}"/>
  <path d="M70.5,46.3 c0-0.8 1.1-1.1 1.5-0.4 c0.4-0.7 1.5-0.4 1.5,0.4 c0,0.9-1.5,1.8-1.5,1.8 s-1.5-0.9-1.5-1.8z" fill="{RED}" opacity=".55"/>
  <path d="M30,47 l0.7,1.6 1.6,0.7 -1.6,0.7 -0.7,1.6 -0.7,-1.6 -1.6,-0.7 1.6,-0.7z" fill="{GREEN}"/>
  <path d="M80,7 l0.5,1.2 1.2,0.5 -1.2,0.5 -0.5,1.2 -0.5,-1.2 -1.2,-0.5 1.2,-0.5z" fill="{GREEN}"/>
</svg>
<div class="txt bubble-txt"><span class="nm">{name} 프로의</span><span class="pick">Pick!</span></div>'''

def tag(name):
    sprig = "".join(f'<line x1="{70+i*2.2}" y1="{13-i*0.9}" x2="{70+i*2.2+(1.6 if k else -1.6)}" y2="{13-i*0.9-2.6}" stroke="{GREEN}" stroke-width="0.55" stroke-linecap="round"/>'
                    for i in range(6) for k in (0,1))
    return f'''<svg viewBox="0 0 {W} {H}" class="art">
  <path d="M15,5 H85 V50 H15 L5,40.5 V14.5 Z" fill="{KRAFT}" />
  <path d="M16.2,7.6 H82.4 V47.4 H16.2 L7.6,39.4 V15.6 Z" fill="none" stroke="#fff" stroke-width="1.1"/>
  <path d="M16.2,7.6 H82.4 V47.4 H16.2 L7.6,39.4 V15.6 Z" fill="none" stroke="{RED}" stroke-width="1.1" stroke-dasharray="1.6 1.6"/>
  <circle cx="13" cy="27.5" r="2.3" fill="#fff" stroke="{INK}" stroke-width="0.35"/>
  <path d="M13,27.5 C9,22 6,17 4.5,10" fill="none" stroke="#fff" stroke-width="1"/>
  <path d="M13,27.5 C9,22 6,17 4.5,10" fill="none" stroke="{RED}" stroke-width="1" stroke-dasharray="1.2 1.2"/>
  <line x1="68.5" y1="14.2" x2="82" y2="8.4" stroke="{GREEN}" stroke-width="0.6" stroke-linecap="round"/>
  {sprig}
  <circle cx="68.2" cy="16" r="1" fill="#fff" stroke="{KRAFT}" stroke-width="0.2"/>
  <circle cx="70.2" cy="16.8" r="0.8" fill="#fff"/>
</svg>
<div class="txt tag-txt"><span class="nm">{name} 프로의</span><span class="pick">Pick <svg viewBox="0 0 10 9" class="heart"><path d="M0,2.6 c0-2.6 3.8-3.6 5-1.2 c1.2-2.4 5-1.4 5,1.2 c0,3.2-5,6.2-5,6.2 s-5-3-5-6.2z" fill="{RED}"/></svg></span></div>'''

def stamp(name):
    return f'''<svg viewBox="0 0 {W} {H}" class="art">
  <g transform="rotate(-14 23 27.5)" opacity=".92">
    <circle cx="23" cy="27.5" r="17" fill="none" stroke="{RED}" stroke-width="1.3"/>
    <circle cx="23" cy="27.5" r="13.6" fill="none" stroke="{RED}" stroke-width="0.4"/>
    <defs><path id="arcT" d="M9.4,27.5 A13.6,13.6 0 0 1 36.6,27.5"/><path id="arcB" d="M7,27.5 A16,16 0 0 0 39,27.5"/></defs>
    <text font-family="Fredoka" font-weight="600" font-size="2.6" fill="{RED}" letter-spacing=".35"><textPath href="#arcT" startOffset="50%" text-anchor="middle" dy="-0.6">2027 SURVIVAL KIT</textPath></text>
    <text font-family="Fredoka" font-weight="600" font-size="2.6" fill="{RED}" letter-spacing=".35"><textPath href="#arcB" startOffset="50%" text-anchor="middle" >★ FOR CEO ★</textPath></text>
    <text x="23" y="30.8" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="9" fill="{RED}">PICK</text>
  </g>
</svg>
<div class="txt stamp-txt"><span class="nm">{name}</span><span class="sub">프로의 Pick</span><span class="cert">2027 생존템 공식 인증</span></div>'''

CONCEPTS = [("bubble", "시안 ① 말풍선", bubble), ("tag", "시안 ② 선물 태그", tag), ("stamp", "시안 ③ 도장", stamp)]

def page(key, title, fn):
    cells = []
    for i, n in enumerate(NAMES):
        c, r = i % COLS, i // COLS
        cells.append(f'<div class="label {key}" style="left:{ML+c*W}mm;top:{MT+r*H}mm">{fn(n)}</div>')
    marks = []
    for c in range(COLS+1):
        x = ML + c*W
        marks += [f'<line x1="{x}" y1="{MT-8}" x2="{x}" y2="{MT-2}"/>', f'<line x1="{x}" y1="{MT+H*ROWS+2}" x2="{x}" y2="{MT+H*ROWS+8}"/>']
    for r in range(ROWS+1):
        y = MT + r*H
        marks += [f'<line x1="{ML-9}" y1="{y}" x2="{ML-2}" y2="{y}"/>', f'<line x1="{ML+W*COLS+2}" y1="{y}" x2="{ML+W*COLS+9}" y2="{y}"/>']
    guides = [f'<line class="g" x1="{ML+W}" y1="{MT}" x2="{ML+W}" y2="{MT+H*ROWS}"/>'] + \
             [f'<line class="g" x1="{ML}" y1="{MT+r*H}" x2="{ML+W*COLS}" y2="{MT+r*H}"/>' for r in range(1, ROWS)]
    ruler_y = 297 - 5.2
    ruler = (f'<line x1="{ML+4}" y1="{ruler_y}" x2="{ML+54}" y2="{ruler_y}" class="ru"/>'
             f'<line x1="{ML+4}" y1="{ruler_y-1.2}" x2="{ML+4}" y2="{ruler_y+1.2}" class="ru"/>'
             f'<line x1="{ML+54}" y1="{ruler_y-1.2}" x2="{ML+54}" y2="{ruler_y+1.2}" class="ru"/>')
    return f'''<section class="sheet">
  <div class="head" style="left:{ML+4}mm">{title} · 라벨 9×5.5cm × 10장</div>
  <div class="head" style="right:{ML+4}mm;text-align:right">인쇄 설정: 실제 크기(100%)</div>
  {''.join(cells)}
  <svg class="marks" viewBox="0 0 210 297">{''.join(marks)}{''.join(guides)}{ruler}</svg>
  <div class="ruler-txt" style="left:{ML+56}mm">← 5cm면 배율 정상</div>
</section>'''

def build(font_links):
    css = f'''
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.sheet {{ position: relative; width: 210mm; height: 297mm; overflow: hidden; page-break-after: always; break-after: page; }}
.sheet:last-child {{ page-break-after: auto; break-after: auto; }}
.head {{ position: absolute; top: 4.6mm; font: 2.6mm "Jua", sans-serif; color: #9A9A9A; }}
.marks {{ position: absolute; inset: 0; width: 210mm; height: 297mm; }}
.marks line {{ stroke: #555; stroke-width: .2; }}
.marks line.g {{ stroke: #D9D9D9; stroke-width: .15; stroke-dasharray: 1 1.5; }}
.marks line.ru {{ stroke: #777; stroke-width: .25; }}
.ruler-txt {{ position: absolute; top: 290.5mm; font: 2.4mm "Jua", sans-serif; color: #9A9A9A; }}
.label {{ position: absolute; width: {W}mm; height: {H}mm; }}
.art {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.txt {{ position: absolute; display: flex; flex-direction: column; color: {INK}; font-family: "Jua", sans-serif; }}
.nm {{ font-family: "Jua", sans-serif; }}
.pick {{ font-family: "Fredoka", sans-serif; font-weight: 700; color: {RED}; line-height: 1; }}
.bubble-txt {{ left: 6mm; top: 5mm; width: 78mm; height: 36mm; align-items: center; justify-content: center; gap: 1.2mm; }}
.bubble-txt .nm {{ font-size: 7.4mm; line-height: 1.05; }}
.bubble-txt .pick {{ font-size: 12mm; }}
.tag-txt {{ left: 22mm; top: 14mm; height: 28mm; justify-content: center; gap: 1.4mm; }}
.tag-txt .nm {{ font-size: 7mm; line-height: 1.05; }}
.tag-txt .pick {{ font-size: 12.5mm; color: {GREEN}; display: flex; align-items: center; gap: 2mm; }}
.heart {{ width: 5.2mm; height: 4.7mm; }}
.stamp-txt {{ left: 45mm; top: 0; height: {H}mm; justify-content: center; }}
.stamp-txt .nm {{ font-size: 12.5mm; line-height: 1.05; letter-spacing: .4mm; }}
.stamp-txt .sub {{ font-size: 6.6mm; color: {RED}; margin-top: .6mm; }}
.stamp-txt .cert {{ font-size: 3.1mm; color: {GREEN}; margin-top: 2.2mm; padding-top: 1.6mm; border-top: .3mm dashed {KRAFT}; }}
'''
    pages = "".join(page(*c) for c in CONCEPTS)
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>프로의 Pick 라벨 시안</title>{font_links}<style>{css}</style></head><body>{pages}</body></html>'

if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "local":
        base = "file:///tmp/claude-0/s/280013658624/scratchpad/fonts/node_modules/@fontsource"
        links = "".join(f'<link rel="stylesheet" href="{base}/{p}">' for p in ["jua/400.css", "fredoka/600.css", "fredoka/700.css"])
    else:
        links = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Jua&display=swap">'
    open(out, "w").write(build(links))
