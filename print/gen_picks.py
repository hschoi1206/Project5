import sys
# 드라이브 'Pick! 직장인 생존 키트' PDF 에서 추출한 팔레트
BG, WINE, BLUSH, INK, SLATE, MUTE = "#FDFBF7", "#8C2D38", "#C99A9E", "#111827", "#334155", "#64748B"
NAMES = ["권정은","김재록","백승연","백현호","윤진호","이규호","이동원","임병석","조광기","최희성"]
W, H, COLS, ROWS = 90, 55, 2, 5
ML, MT = (210 - W*COLS)/2, (297 - H*ROWS)/2

def classic(n):
    return f'''<div class="fr1"></div><div class="fr2"></div>
<div class="c">
  <p class="eyebrow">2026 YEAR-END CURATION BOX</p>
  <p class="nm">{n} 프로<span class="sp">’s Pick</span></p>
  <span class="rule"></span>
  <p class="sub">경발협 위원 10인 Pick! 직장인 생존 키트</p>
</div>'''

def namefirst(n):
    return f'''<div class="fr2 b"></div>
<div class="c">
  <p class="nm2">{n}</p>
  <p class="sp2">프로’s Pick</p>
  <span class="rule"></span>
  <p class="sub">SK에코플랜트 경발협 · 2026. 12. 11</p>
</div>'''

VARIANTS = [("A", "시안 A · 클래식 (삽지와 동일한 이중 프레임)", classic), ("B", "시안 B · 이름 강조", namefirst)]

def page(key, title, fn):
    cells = "".join(f'<div class="label v{key}" style="left:{ML+(i%COLS)*W}mm;top:{MT+(i//COLS)*H}mm">{fn(n)}</div>' for i, n in enumerate(NAMES))
    m = []
    for c in range(COLS+1):
        x = ML + c*W
        m += [f'<line x1="{x}" y1="{MT-7}" x2="{x}" y2="{MT-2}"/>', f'<line x1="{x}" y1="{MT+H*ROWS+2}" x2="{x}" y2="{MT+H*ROWS+7}"/>']
    for r in range(ROWS+1):
        y = MT + r*H
        m += [f'<line x1="{ML-9}" y1="{y}" x2="{ML-2}" y2="{y}"/>', f'<line x1="{ML+W*COLS+2}" y1="{y}" x2="{ML+W*COLS+9}" y2="{y}"/>']
    ry = 297 - 5.2
    ruler = (f'<line x1="{ML+4}" y1="{ry}" x2="{ML+54}" y2="{ry}" class="ru"/><line x1="{ML+4}" y1="{ry-1.2}" x2="{ML+4}" y2="{ry+1.2}" class="ru"/>'
             f'<line x1="{ML+54}" y1="{ry-1.2}" x2="{ML+54}" y2="{ry+1.2}" class="ru"/>')
    return f'''<section class="sheet">
  <div class="head" style="left:{ML+4}mm">{title}</div>
  <div class="head" style="right:{ML+4}mm">9×5.5cm × 10 · 인쇄: 실제 크기(100%)</div>
  {cells}
  <svg class="marks" viewBox="0 0 210 297">{''.join(m)}{ruler}</svg>
  <div class="ruler-txt" style="left:{ML+56}mm">← 5cm면 배율 정상</div>
</section>'''

CSS = f'''
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: "Noto Sans KR", sans-serif; color: {INK}; word-break: keep-all; }}
.sheet {{ position: relative; width: 210mm; height: 297mm; overflow: hidden; break-after: page; }}
.sheet:last-child {{ break-after: auto; }}
.head {{ position: absolute; top: 4.6mm; font-size: 2.5mm; color: #9AA1AB; }}
.marks {{ position: absolute; inset: 0; width: 210mm; height: 297mm; }}
.marks line {{ stroke: #666; stroke-width: .2; }}
.marks line.ru {{ stroke: #888; stroke-width: .25; }}
.ruler-txt {{ position: absolute; top: 290.4mm; font-size: 2.3mm; color: #9AA1AB; }}

.label {{ position: absolute; width: {W}mm; height: {H}mm; background: {BG}; }}
.fr1 {{ position: absolute; inset: 3.2mm; border: .45mm solid {WINE}; }}
.fr2 {{ position: absolute; inset: 5.4mm; border: .18mm solid {BLUSH}; }}
.fr2.b {{ inset: 3.6mm; border-color: {WINE}; border-width: .25mm; }}
.c {{ position: absolute; inset: 5.4mm; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }}
.eyebrow {{ font-weight: 700; font-size: 1.75mm; letter-spacing: .55mm; color: {WINE}; margin-left: .55mm; }}
.nm {{ font-weight: 700; font-size: 6.4mm; letter-spacing: -.05mm; margin: 3.4mm 0 2.8mm; line-height: 1.1; }}
.sp {{ color: {WINE}; }}
.rule {{ display: block; width: 9mm; height: .4mm; background: {WINE}; }}
.sub {{ font-size: 2.15mm; color: {SLATE}; margin-top: 2.8mm; }}
.nm2 {{ font-weight: 800; font-size: 9.4mm; letter-spacing: 1.2mm; margin-left: 1.2mm; line-height: 1.05; }}
.sp2 {{ font-weight: 700; font-size: 4.2mm; color: {WINE}; letter-spacing: .25mm; margin: 1.6mm 0 3mm; }}
.vB .sub {{ color: {MUTE}; margin-top: 2.6mm; letter-spacing: .1mm; }}
'''

def build(links):
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>프로\'s Pick 라벨</title>{links}<style>{CSS}</style></head><body>{"".join(page(*v) for v in VARIANTS)}</body></html>'

if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "local":
        base = "file:///tmp/claude-0/s/280013658624/scratchpad/fonts/node_modules/@fontsource/noto-sans-kr"
        links = "".join(f'<link rel="stylesheet" href="{base}/{w}.css">' for w in (400, 500, 700, 800))
    else:
        links = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap">'
    open(out, "w").write(build(links))
