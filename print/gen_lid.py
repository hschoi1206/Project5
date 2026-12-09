import sys
RED, GREEN, KRAFT, INK, CREAM, SOFT = "#B3243A", "#2F5D3A", "#EAD7B7", "#3B2B2B", "#FFF8EF", "#8C7F78"

# 하루 흐름 순서 (출근 → 퇴근)
KIT = [
  # 상황(설명서),                     아이템,            위원,    용법(처방전)
  ("출근 직후, 정신이 아직 출근 전일 때",   "드립백 커피",       "이동원", "1일 1포 · 출근 직후"),
  ("오전 결재가 한꺼번에 몰려올 때",       "정관장 에브리타임",  "권정은", "1일 1포 · 결재 몰리는 오전"),
  ("서명하고 메모할 일이 끝이 없을 때",     "볼펜",             "조광기", "수시로 · 서명이 필요할 때"),
  ("회의가 세 개 연달아 잡힌 날",          "다크초콜릿",        "김재록", "1회 1조각 · 연속 회의 후"),
  ("오후 3시, 커피는 이미 두 잔째일 때",    "오설록 티",         "최희성", "1일 1잔 · 오후 3시"),
  ("보고서 글씨가 뿌옇게 보일 때",          "안경 클리너",       "임병석", "필요 시 · 화면이 흐릴 때"),
  ("말씀을 많이 하셔서 입술이 마를 때",     "립밤",             "백승연", "수시로 · 말씀 많이 하신 날"),
  ("서류를 넘기다 손이 거칠어졌을 때",       "핸드크림",          "백현호", "1일 2회 이상 · 서류 넘긴 후"),
  ("피곤이 한 주 내내 쌓였을 때",           "오쏘몰 이뮨",       "윤진호", "1일 1병 · 피곤이 쌓인 주"),
  ("딱 15분만 아무 생각 없이 쉬고 싶을 때", "모래시계",          "이규호", "1일 1회 · 15분간 아무것도 하지 않기"),
]

def manual():
    rows = ""
    for i, (sit, item, who, _) in enumerate(KIT):
        rows += f'''<li class="m-row"><span class="m-no">{i+1}</span>
          <span class="m-body"><span class="m-sit">{sit}</span>
          <span class="m-item">{item}<span class="m-who">{who} 프로 추천</span></span></span></li>'''
    return f'''<section class="sheet manual">
  <header class="m-head">
    <div>
      <p class="m-model">MODEL CEO-2027 · 경발협 위원 10인 공동 개발</p>
      <h1 class="m-title">CEO 생존 키트 사용설명서</h1>
      <p class="m-lead">열어보시면, 내년이 조금 덜 피곤해집니다.</p>
    </div>
    <div class="m-spec">
      <div><b>구성품</b> 생존템 10종</div>
      <div><b>개발</b> 경발협 위원 10인</div>
      <div><b>권장 사용법</b> 지칠 때 하나씩</div>
    </div>
  </header>
  <p class="m-sub">이럴 땐, 이렇게 꺼내 쓰세요</p>
  <ol class="m-list">{rows}</ol>
  <footer class="m-foot">
    <b>주의사항</b>
    <span>한 번에 다 쓰지 마시고, 지치실 때 하나씩</span>
    <span>위원별 응원 카드가 함께 들어 있습니다</span>
    <span>품질보증 2027.12.31까지 (연장 가능)</span>
  </footer>
</section>'''

def rx():
    rows = "".join(f'<tr><td class="r-no">{i+1}</td><td class="r-item">{item}</td><td>{dose}</td><td class="r-who">{who}</td></tr>'
                   for i, (_, item, who, dose) in enumerate(KIT))
    return f'''<section class="sheet rx">
  <div class="r-frame">
    <aside class="r-side">
      <p class="r-clinic">경발협 생존의원</p>
      <h1 class="r-title">처 방 전</h1>
      <table class="r-info">
        <tr><th>환자</th><td>사장님</td></tr>
        <tr><th>진단명</th><td>만성 바쁨, 결재 과다</td></tr>
        <tr><th>처방일</th><td>2026년 12월</td></tr>
        <tr><th>처방 기간</th><td>2027년 1년간</td></tr>
      </table>
      <div class="r-note">
        <b>소견</b>
        <p>무리하지 마시고, 오른쪽 처방을 하루 하나씩 지켜주십시오. 처방 효과는 꾸준히 복용하실 때 가장 큽니다.</p>
      </div>
      <div class="r-sign">
        <span>처방의 · 경발협 위원 10인</span>
        <svg viewBox="0 0 40 40" class="r-stamp"><g transform="rotate(-12 20 20)">
          <circle cx="20" cy="20" r="17" fill="none" stroke="{RED}" stroke-width="1.4"/>
          <circle cx="20" cy="20" r="13.5" fill="none" stroke="{RED}" stroke-width=".5"/>
          <text x="20" y="18.2" text-anchor="middle" font-family="Jua" font-size="6.2" fill="{RED}">경발협</text>
          <text x="20" y="25.8" text-anchor="middle" font-family="Jua" font-size="6.2" fill="{RED}">생존의원</text></g></svg>
      </div>
    </aside>
    <div class="r-main">
      <p class="r-rx">Rx 처방 내역</p>
      <table class="r-table">
        <thead><tr><th></th><th>처방 약품</th><th>용법 · 용량</th><th>처방의</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
      <p class="r-warn">본 처방은 부작용이 없으며, 웃음이 날 수 있습니다.</p>
    </div>
  </div>
</section>'''

def receipt():
    lines = "".join(f'<div class="t-line"><span>{item}</span><span class="t-qty">1</span><span class="t-who">{who}</span></div>'
                    for (_, item, who, _) in KIT)
    bars = ""
    x = 0
    import random; random.seed(2027)
    while x < 62:
        w = random.choice([0.4, 0.4, 0.7, 1.0]); bars += f'<rect x="{x}" y="0" width="{w}" height="10"/>'; x += w + random.choice([0.4, 0.6, 0.9])
    zig = "".join(f'L{i*3+1.5},{4 if i%1==0 else 0} L{i*3+3},0 ' for i in range(30))
    return f'''<section class="sheet receipt">
  <div class="t-left">
    <p class="t-kicker">경발협 위원 10인이 사장님께</p>
    <h1 class="t-title">결제는<br>응원으로<br>끝났습니다</h1>
    <p class="t-lead">위원 10명이 평소 직접 쓰고 먹는 생존템을 하나씩 골라 담았습니다. 지치실 때 하나씩 꺼내 쓰세요.</p>
  </div>
  <div class="t-paper">
    <p class="t-shop">경발협 생존상회</p>
    <p class="t-meta">주문번호 2027-0001<br>2026.12 · 경영발전협의회 위원 10인</p>
    <div class="t-hr"></div>
    <div class="t-line t-headrow"><span>품목</span><span class="t-qty">수량</span><span class="t-who">담은 사람</span></div>
    <div class="t-hr thin"></div>
    {lines}
    <div class="t-hr"></div>
    <div class="t-sum"><span>합계</span><span>10종 / 10개</span></div>
    <div class="t-sum"><span>결제 금액</span><span>응원 10인분</span></div>
    <div class="t-sum"><span>결제 수단</span><span>진심 (일시불)</span></div>
    <div class="t-hr"></div>
    <p class="t-policy">교환·환불 불가 (진심이라서)<br>유효기간 2027.12.31 · 자동 연장</p>
    <svg viewBox="0 0 62 10" class="t-bar" preserveAspectRatio="none"><g fill="{INK}">{bars}</g></svg>
    <p class="t-thanks">THANK YOU, CEO</p>
    <svg viewBox="0 0 90 4" class="t-zig" preserveAspectRatio="none"><path d="M0,0 {zig} L90,0 Z" fill="#fff"/></svg>
  </div>
</section>'''

CSS = f'''
@page {{ size: A4 landscape; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: "Gowun Dodum", sans-serif; color: {INK}; word-break: keep-all; }}
.sheet {{ position: relative; width: 297mm; height: 210mm; overflow: hidden; break-after: page; padding: 20mm 22mm; }}
.sheet:last-child {{ break-after: auto; }}
b {{ font-family: "Jua", sans-serif; font-weight: 400; }}

/* ① 사용설명서 */
.manual {{ display: flex; flex-direction: column; }}
.m-head {{ display: flex; justify-content: space-between; align-items: flex-end; padding-bottom: 5mm; border-bottom: .8mm solid {INK}; }}
.m-model {{ font-size: 3.4mm; color: {SOFT}; letter-spacing: .1mm; }}
.m-title {{ font-family: "Jua"; font-weight: 400; font-size: 13mm; line-height: 1.15; margin: 1.5mm 0 1.5mm; }}
.m-lead {{ font-family: "Jua"; font-size: 5.4mm; color: {RED}; }}
.m-spec {{ font-size: 3.6mm; line-height: 1.75; text-align: right; color: {SOFT}; }}
.m-spec b {{ color: {INK}; margin-right: 2mm; }}
.m-sub {{ font-family: "Jua"; font-size: 4.4mm; color: {GREEN}; margin: 4.5mm 0 2.5mm; }}
.m-list {{ list-style: none; display: grid; grid-template-columns: 1fr 1fr; grid-auto-flow: column; grid-template-rows: repeat(5, 1fr); column-gap: 12mm; flex: 1; }}
.m-row {{ display: flex; align-items: center; gap: 4mm; border-bottom: .25mm dashed {KRAFT}; }}
.m-no {{ flex: none; width: 8mm; height: 8mm; border-radius: 50%; background: {RED}; color: #fff; display: grid; place-items: center; font-family: "Jua"; font-size: 4.2mm; }}
.m-body {{ display: flex; flex-direction: column; gap: .6mm; }}
.m-sit {{ font-size: 3.9mm; color: {SOFT}; }}
.m-item {{ font-family: "Jua"; font-size: 5.6mm; display: flex; align-items: baseline; gap: 2.5mm; }}
.m-who {{ font-family: "Gowun Dodum"; font-size: 3.4mm; color: {GREEN}; }}
.m-foot {{ margin-top: 4mm; padding: 3mm 4mm; background: {CREAM}; border-radius: 2mm; font-size: 3.4mm; display: flex; gap: 5mm; align-items: center; flex-wrap: nowrap; white-space: nowrap; }}
.m-foot b {{ color: {RED}; font-size: 3.8mm; }}
.m-foot span::before {{ content: "· "; color: {RED}; }}

/* ② 처방전 */
.r-frame {{ display: grid; grid-template-columns: 78mm 1fr; gap: 10mm; height: 100%; border: .6mm solid {GREEN}; border-radius: 3mm; padding: 9mm 10mm; }}
.r-side {{ display: flex; flex-direction: column; border-right: .3mm solid {KRAFT}; padding-right: 9mm; }}
.r-clinic {{ font-family: "Jua"; font-size: 4.2mm; color: {GREEN}; }}
.r-title {{ font-family: "Jua"; font-weight: 400; font-size: 15mm; letter-spacing: 2mm; margin: 1mm 0 5mm; }}
.r-info {{ border-collapse: collapse; width: 100%; font-size: 3.9mm; }}
.r-info th {{ text-align: left; font-family: "Jua"; font-weight: 400; color: {SOFT}; width: 21mm; padding: 1.9mm 0; border-bottom: .25mm solid {KRAFT}; }}
.r-info td {{ padding: 1.9mm 0; border-bottom: .25mm solid {KRAFT}; }}
.r-note {{ margin-top: 5mm; font-size: 3.7mm; line-height: 1.65; }}
.r-note b {{ color: {GREEN}; display: block; margin-bottom: 1mm; }}
.r-sign {{ margin-top: auto; display: flex; align-items: center; justify-content: space-between; font-family: "Jua"; font-size: 3.9mm; }}
.r-stamp {{ width: 22mm; height: 22mm; opacity: .9; }}
.r-main {{ display: flex; flex-direction: column; }}
.r-rx {{ font-family: "Jua"; font-size: 5.2mm; color: {RED}; margin-bottom: 2.5mm; }}
.r-table {{ border-collapse: collapse; width: 100%; font-size: 3.8mm; }}
.r-table th {{ font-family: "Jua"; font-weight: 400; text-align: left; color: #fff; background: {GREEN}; padding: 2mm 2.5mm; font-size: 3.7mm; }}
.r-table td {{ padding: 2.45mm 2.5mm; border-bottom: .25mm solid {KRAFT}; }}
.r-table tbody tr:nth-child(odd) td {{ background: {CREAM}; }}
.r-no {{ width: 7mm; color: {SOFT}; font-family: "Jua"; }}
.r-item {{ font-family: "Jua"; font-size: 4.4mm; }}
.r-who {{ font-family: "Jua"; color: {RED}; white-space: nowrap; }}
.r-warn {{ margin-top: auto; font-size: 3.4mm; color: {SOFT}; text-align: right; }}

/* ③ 영수증 */
.receipt {{ display: grid; grid-template-columns: 1fr 92mm; gap: 18mm; align-items: center; background: {CREAM}; }}
.t-left {{ padding-left: 6mm; }}
.t-kicker {{ font-family: "Jua"; font-size: 5mm; color: {GREEN}; margin-bottom: 4mm; }}
.t-title {{ font-family: "Jua"; font-weight: 400; font-size: 21mm; line-height: 1.12; color: {RED}; }}
.t-lead {{ margin-top: 7mm; font-size: 4.6mm; line-height: 1.75; max-width: 110mm; }}
.t-paper {{ position: relative; background: #fff; padding: 7mm 7mm 9mm; font-family: "Nanum Gothic Coding", monospace; font-size: 3.4mm; box-shadow: 0 .6mm 2mm rgba(59,43,43,.18); }}
.t-shop {{ text-align: center; font-weight: 700; font-size: 5mm; letter-spacing: .6mm; }}
.t-meta {{ text-align: center; font-size: 2.9mm; color: {SOFT}; margin-top: 1.5mm; line-height: 1.5; }}
.t-hr {{ border-top: .35mm dashed {INK}; margin: 2.6mm 0; }}
.t-hr.thin {{ border-top-width: .2mm; margin: 1.6mm 0; opacity: .5; }}
.t-line {{ display: grid; grid-template-columns: 1fr 9mm 15mm; padding: .9mm 0; }}
.t-headrow {{ color: {SOFT}; font-size: 2.9mm; }}
.t-qty {{ text-align: center; }}
.t-who {{ text-align: right; }}
.t-sum {{ display: flex; justify-content: space-between; padding: .7mm 0; font-weight: 700; }}
.t-sum:nth-of-type(2) span:last-child {{ color: {RED}; }}
.t-policy {{ text-align: center; font-size: 2.9mm; color: {SOFT}; line-height: 1.6; }}
.t-bar {{ display: block; width: 62mm; height: 9mm; margin: 3mm auto 1mm; }}
.t-thanks {{ text-align: center; font-size: 3mm; letter-spacing: 1mm; }}
.t-zig {{ position: absolute; left: 0; bottom: -3.9mm; width: 100%; height: 4mm; }}
'''

def build(links):
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>상자 안쪽 A4 시안</title>{links}<style>{CSS}</style></head><body>{manual()}{rx()}{receipt()}</body></html>'

if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    if mode == "local":
        base = "file:///tmp/claude-0/s/280013658624/scratchpad/fonts/node_modules/@fontsource"
        links = "".join(f'<link rel="stylesheet" href="{base}/{p}">' for p in ["jua/400.css", "gowun-dodum/400.css", "nanum-gothic-coding/400.css", "nanum-gothic-coding/700.css"])
    else:
        links = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&family=Nanum+Gothic+Coding:wght@400;700&display=swap">'
    open(out, "w").write(build(links))
