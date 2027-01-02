# 앱 개인정보 처리방침·지원 페이지

App Store 제출에 쓰는 페이지예요. GitHub Pages로 공개돼요.

| 앱 | 개인정보 처리방침 | 지원·문의 |
|---|---|---|
| 새벽 육아 기록 | `babylog/privacy/` | `babylog/support/` |
| 말씀 책장 | `reading-plan/privacy/` | `reading-plan/support/` |
| 시급노트 | `alba-pay/privacy/` | `alba-pay/support/` |
| 한 줄 서랍 | `quote-drawer/privacy/` | `quote-drawer/support/` |
| 말씀 필사 | `pilsa/privacy/` | `pilsa/support/` |
| 대화가 필요해 | `couple-talk/privacy/` | `couple-talk/support/` |

## 앱 이름·문구 바꾸기

1. `build.py` 위쪽 `APPS`에서 `name`(앱 이름)이나 `effective`(시행일)를 고쳐요.
2. `python3 build.py` 를 돌리면 HTML이 모두 새로 만들어져요.
3. 커밋하고 올리면 몇 분 뒤 페이지가 바뀌어요.

주소 조각(`babylog`, `reading-plan`, `alba-pay`, `quote-drawer`, `pilsa`, `couple-talk`)은 바꾸지 마세요. 스토어와 앱에 넣은 링크가 깨져요.
