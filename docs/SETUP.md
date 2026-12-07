# 설정 가이드 (Apps Script 백엔드 + GitHub Pages)

소요 시간은 약 10분입니다. 끝나면 `config.js`에 **URL 1개**만 넣으면 됩니다.

## 1단계. Google 스프레드시트 + Apps Script

1. [sheets.new](https://sheets.new)에서 새 스프레드시트를 만듭니다. (예: `CEO 생존템 제출`)
   - 이 시트는 **프로님 계정에만 비공개**로 둡니다. 공유하지 마세요.
2. 메뉴에서 **확장 프로그램 → Apps Script**를 엽니다.
3. 기본 `Code.gs` 내용을 모두 지우고 저장소의 [`backend/Code.gs`](../backend/Code.gs) 전체를 붙여넣은 뒤 저장(💾)합니다.
4. **관리자 비밀번호 설정**: 왼쪽 ⚙️ **프로젝트 설정 → 스크립트 속성 → 스크립트 속성 추가**
   - 속성: `ADMIN_PASSWORD` / 값: 12자 이상 임의 문자열 (예: `Gyeongbal-2027!pick`)
   - 이 값은 서버에만 저장되고 GitHub에는 올라가지 않습니다.
5. **배포 → 새 배포** 순서로 진행합니다.
   - 유형 선택(⚙️): **웹 앱**
   - 다음 사용자 인증 정보로 실행: **나(본인 계정)**
   - 액세스 권한이 있는 사용자: **모든 사용자** (로그인 없이 위원들이 제출할 수 있게 함)
   - **배포**를 누른 뒤 권한 승인 화면에서 *고급 → (안전하지 않음)으로 이동 → 허용*을 선택합니다. 본인이 만든 스크립트라 뜨는 경고입니다.
6. 발급된 **웹 앱 URL**(`https://script.google.com/macros/s/AKfy.../exec`)을 복사합니다.
7. 브라우저 주소창에 그 URL을 열어 `{"ok":true,"taken":[]}`가 나오면 정상입니다.
   - 시트에 `submissions` 탭은 첫 요청 때 자동으로 생성됩니다.

> **코드를 수정했다면** *배포 → 배포 관리 → ✏️ → 버전: 새 버전 → 배포*로 다시 배포해야 반영됩니다. 이렇게 하면 URL은 그대로 유지됩니다.

## 2단계. 프론트엔드 연결

`config.js`를 열어 URL을 넣습니다.

```js
window.APP_CONFIG = {
  API_URL: "https://script.google.com/macros/s/AKfy.../exec",
  REFRESH_MS: 15000
};
```

URL이 비어 있으면 **데모 모드**로 동작합니다. 데모 모드는 그 브라우저에만 저장되고, 관리자 비밀번호는 `demo`입니다.

## 3단계. GitHub Pages 배포

저장소 `hschoi1206/project5`는 **공개(public)** 상태라 무료로 Pages를 쓸 수 있습니다.

**웹에서 설정:** 저장소 → *Settings → Pages → Build and deployment*
- Source: **Deploy from a branch**
- Branch: `main` / `/ (root)` → **Save**
- 1~2분 뒤 `https://hschoi1206.github.io/project5/`에서 열립니다.

**CLI로 설정** (작업 브랜치를 `main`으로 올린 뒤 Pages 켜기):

```bash
git push origin claude/optimistic-allen-gqcnsj:main
```

```bash
gh api -X POST repos/hschoi1206/project5/pages -f "source[branch]=main" -f "source[path]=/"
```

```bash
gh api repos/hschoi1206/project5/pages --jq .html_url
```

- 위원 링크: `https://hschoi1206.github.io/project5/`
- 관리자 링크: `https://hschoi1206.github.io/project5/admin.html` (위원들에게 공유하지 마세요)

## 4단계. 운영 전 점검 (5분)

1. 위원 링크를 카카오톡 '나와의 채팅'에 보내 인앱 브라우저로 열어봅니다.
2. 테스트 이름(예: `테스트`)으로 1건 제출 → 상단 `전체 1/10명 완료`가 나오는지 확인합니다.
3. `admin.html`에서 비밀번호로 열람하고 CSV 다운로드를 확인합니다.
4. **스프레드시트에서 테스트 행을 삭제합니다.** 행을 지우면 해당 아이템이 다시 열립니다.
5. 단톡방에 링크를 공유합니다.

## 운영 중 자주 하는 일

| 상황 | 방법 |
|---|---|
| 위원이 잘못 골라 변경 요청 | 시트에서 해당 행 삭제 → 위원이 다시 제출 |
| 제출 내역을 엑셀로 받기 | `admin.html` → CSV 다운로드 (한글 깨짐 방지 BOM 포함) 또는 시트에서 *파일 → 다운로드 → CSV* |
| 관리자 비밀번호 5회 오류로 잠김 | 10분 뒤 자동 해제 |
| 비밀번호 변경 | 스크립트 속성 `ADMIN_PASSWORD` 값 수정 (재배포 불필요) |
| 마감 후 접수 막기 | 10명이 차면 자동 마감. 더 일찍 닫으려면 *배포 관리 → 보관처리(Archive)* |

## 보안/프라이버시 구조

- 공개 API(`status`, `submit`)가 돌려주는 값은 `item_id`, `category` 두 가지뿐입니다. 위원명과 메시지는 어떤 응답에도 들어가지 않습니다.
- 선착순 판정은 서버의 `LockService` 안에서 읽기→검증→쓰기를 한 번에 처리합니다. 화면의 버튼 비활성화는 편의 기능이고, 최종 판정은 항상 서버가 합니다.
- 관리자 비밀번호는 서버(스크립트 속성)에서만 비교합니다. 페이지 소스에 비밀번호가 없어서, 공개 저장소에 올라가도 안전합니다.
- 알려진 한계: 웹 앱 URL을 아는 사람은 위원이 아니어도 제출할 수 있습니다. 링크를 단톡방에만 공유하고, 이상한 제출은 시트에서 지우면 됩니다.
