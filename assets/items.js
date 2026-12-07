// 아이템 카탈로그. backend/Code.gs 의 ITEMS 와 id·category 가 반드시 일치해야 합니다.
window.CATALOG = {
  MAX_TOTAL: 10,
  FOOD_LIMIT: 4,
  CATEGORIES: {
    food:   { label: "먹을것" },
    care:   { label: "힐링/케어" },
    desk:   { label: "업무/데스크" }
  },
  ITEMS: [
    { id: "coffee",    category: "food", short: "드립커피", name: "스페셜티 드립백 커피", detail: "테라로사/프릳츠 등",
      example: "아침에 정신 깨울 때 제가 매일 마시는 커피입니다. 맛있어서 골랐습니다." },
    { id: "redginseng", category: "food", short: "정관장", name: "정관장 에브리타임", detail: "소포장 스틱",
      example: "체력 떨어질 때 제일 확실한 것 같아서 넣었습니다. 바쁘실 때마다 하나씩 챙겨 드세요." },
    { id: "tea",       category: "food", short: "티백", name: "오설록 / TWG 프리미엄 티백", detail: "",
      example: "오후에 커피 대신 속 편하게 마시기 좋은 차라서 골라봤습니다." },
    { id: "chocolate", category: "food", short: "초콜릿", name: "고함량 다크초콜릿", detail: "발로나/고디바 등",
      example: "오후에 당 떨어질 때 서랍에서 꺼내 먹는 비상식량입니다." },
    { id: "lipbalm",   category: "care", short: "립밤", name: "보습 립밤", detail: "키엘/버츠비/록시땅 등",
      example: "12월이라 사무실이 너무 건조해서 제 주머니에도 늘 들어있는 필수템입니다." },
    { id: "handcream", category: "care", short: "핸드크림", name: "프리미엄 핸드크림", detail: "이솝/록시땅 등",
      example: "겨울철에 손 트는 거 막아주는 데 제일 무난하고 좋아서 선택했습니다." },
    { id: "vitamin",   category: "care", short: "오쏘몰", name: "오쏘몰 이뮨", detail: "또는 고함량 멀티비타민 소포장",
      example: "연말이라 피로가 많이 쌓이실 것 같아 직원들 사이에서 인기 많은 비타민으로 넣었습니다." },
    { id: "eyemask",   category: "care", short: "온열안대", name: "일회용 온열 수면안대", detail: "메구리즘 등",
      example: "모니터 오래 보고 퇴근한 날 눈 피로 푸는 데 최고라서 추천합니다." },
    { id: "pen",       category: "desk", short: "필기구", name: "고급 필기구 1자루", detail: "라미 사파리/제트스트림 프라임 등",
      example: "메모할 때 손에 제일 잘 감기는 펜입니다. 서류 보실 때 편하게 쓰셨으면 합니다." },
    { id: "cleaner",   category: "desk", short: "클리너", name: "안경/액정 클리너 키트", detail: "자이스 렌즈 와이프",
      example: "안경이나 스마트폰, 노트북 화면 깨끗하게 닦을 때 은근히 쓸모가 많아서 골랐습니다." }
  ],
  CUSTOM: {
    id: "custom", name: "원하는 아이템 직접 제안하기",
    example: "평소 업무할 때 정말 유용하게 쓰는 아이템이라 사장님께도 추천드립니다."
  }
};
