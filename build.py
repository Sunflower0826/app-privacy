#!/usr/bin/env python3
"""앱 개인정보 처리방침·지원 페이지 만들기.

앱 이름·이메일·시행일을 바꾸려면 아래 APPS와 CONTACT만 고치고
`python3 build.py` 를 다시 돌리면 모든 HTML이 새로 만들어져요.
주소(babylog, reading-plan)는 앱 이름과 상관없이 그대로 두세요.
App Store Connect와 앱 안에 이미 넣은 링크가 깨지지 않아요.
"""
from html import escape
from pathlib import Path

CONTACT = "ashedid0303@gmail.com"
DEVELOPER = "Sunflower"  # 페이지 아래 '만든 사람' 이름

APPS = {
    # 주소 조각(바꾸지 마세요): 설정
    "babylog": {
        "name": "새벽 육아 기록",  # 앱 이름이 정해지면 여기만 바꾸기
        "summary": "가입 없이 쓰는 새벽 수유·수면 기록 앱",
        "effective": "2026년 12월 18일",
        "stored": "아기 이름과 기록(수유, 기저귀, 수면, 체온, 투약, 메모 등)",
        "purpose": "기록 목록, 통계, 루틴을 보여 주는 데에만 쓰입니다.",
        "permissions": "앱은 카메라, 마이크, 위치, 연락처, 사진, 알림 같은 기기 권한을 요청하지 않습니다.",
        "extra": [
            ("아동의 정보",
             "앱은 보호자가 쓰는 앱이며, 아기에 관한 기록은 보호자의 기기에만 저장됩니다. "
             "개발자는 이 기록을 볼 수 없습니다."),
        ],
        "faq": [
            ("기록은 어디에 저장되나요?",
             "이 휴대폰 안에만 저장돼요. 회원가입이 없고, 개발자나 다른 회사의 서버로 보내지 않아요."),
            ("앱을 지우면 기록은 어떻게 되나요?",
             "앱을 지우면 기록과 앱 안 백업이 함께 지워져요. 지우기 전에 꼭 필요한 기록이 없는지 확인해 주세요."),
            ("휴대폰을 바꾸면 기록을 옮길 수 있나요?",
             "iPhone의 기기 백업(iCloud 백업 또는 컴퓨터 백업)으로 새 휴대폰을 설정하면 앱 기록도 함께 옮겨질 수 있어요."),
            ("이 앱이 의료 조언을 하나요?",
             "아니요. 기록을 돕는 앱이에요. 아기가 아프거나 걱정되면 의사나 119에 바로 연락해 주세요."),
        ],
    },
    "reading-plan": {
        "name": "말씀 책장",
        "summary": "언제든 시작하는 성경 1독 계획 앱",
        "effective": "2026년 12월 18일",
        "stored": "성경 읽기 계획(시작한 날, 목표, 쉬는 요일, 알림 시간)과 읽은 기록",
        "purpose": "오늘 읽을 곳, 진도, 일정을 보여 주고 읽기 알림을 보내는 데에만 쓰입니다.",
        "permissions": (
            "앱은 이용자가 허락한 경우에만 알림 권한을 씁니다. 읽기 알림은 이용자의 기기 안에서 "
            "예약되는 알림이며, 서버를 거치지 않습니다. 알림은 iPhone 설정에서 언제든 끌 수 있습니다. "
            "그 밖에 카메라, 마이크, 위치, 연락처, 사진 같은 권한은 요청하지 않습니다."
        ),
        "extra": [],
        "faq": [
            ("읽기 기록은 어디에 저장되나요?",
             "이 휴대폰 안에만 저장돼요. 회원가입이 없고, 개발자나 다른 회사의 서버로 보내지 않아요."),
            ("알림이 오지 않아요.",
             "iPhone 설정 → 알림 → 말씀 책장에서 '알림 허용'이 켜져 있는지 확인해 주세요. "
             "앱의 설정 탭에서 알림 시간도 다시 정할 수 있어요."),
            ("며칠 밀렸어요. 계획을 다시 세워야 하나요?",
             "아니요. 오늘 화면에서 밀린 장을 남은 날에 나눠 담거나 끝나는 날을 미룰 수 있어요. "
             "읽은 기록은 그대로 남아요."),
            ("앱을 지우면 어떻게 되나요?",
             "계획과 읽은 기록이 함께 지워져요."),
            ("어떤 성경 번역을 쓰나요?",
             "개역한글판 본문을 씁니다."),
        ],
    },
    "alba-pay": {
        "name": "시급노트",
        "summary": "광고 없이 쓰는 알바 근무·급여 기록 앱",
        "effective": "2026년 12월 23일",
        "stored": "근무지 정보(이름, 시급과 시급이 바뀐 날, 급여일, 계산 설정), 근무 기록(날짜, 출퇴근 시간, 휴게 시간, 메모), 입금액 기록, 알림 설정",
        "purpose": "예상 급여와 계산 내역, 사장님께 보낼 근무표를 보여 주고, 이용자가 켠 경우 퇴근 후 확인 알림을 보내는 데에만 쓰입니다.",
        "permissions": (
            "앱은 카메라, 마이크, 위치, 연락처 같은 기기 권한을 요청하지 않습니다. "
            "알림 권한은 이용자가 앱에서 '퇴근 후 확인 알림'을 켤 때에만 묻습니다. 이 알림은 이용자의 기기 안에서 "
            "예약되는 알림이며, 서버를 거치지 않습니다. 알림은 앱의 설정 탭이나 iPhone 설정에서 언제든 끌 수 있습니다. "
            "근무표 이미지와 백업 파일은 iPhone의 공유 화면으로 보내며, 어디로 보낼지는 이용자가 직접 선택합니다. "
            "공유 화면에서 '이미지 저장'을 누르면 사진 앱에 사진을 추가하는 권한을 물을 수 있으며, "
            "이 권한은 저장에만 쓰고 사진을 읽지 않습니다. 백업에서 복원할 때는 이용자가 선택한 파일 하나만 읽습니다."
        ),
        "extra": [
            ("계산 결과에 대해",
             "앱이 보여 주는 금액은 이용자가 입력한 근무를 바탕으로 계산한 예상 금액이며, "
             "실제 지급액이나 법적 판단을 대신하지 않습니다."),
        ],
        "faq": [
            ("기록은 어디에 저장되나요?",
             "이 휴대폰 안에만 저장돼요. 회원가입이 없고, 개발자나 다른 회사의 서버로 보내지 않아요."),
            ("휴대폰을 바꾸면 기록을 옮길 수 있나요?",
             "설정 탭의 '백업 파일 만들기'로 파일을 만들어 두고, 새 휴대폰에서 '백업에서 복원'을 눌러 그 파일을 선택하면 돼요. "
             "iPhone의 기기 백업으로 새 휴대폰을 설정해도 함께 옮겨질 수 있어요."),
            ("앱을 삭제하면 어떻게 되나요?",
             "근무 기록이 함께 삭제돼요. 삭제하기 전에 백업 파일을 만들어 두세요."),
            ("계산된 금액이 실제 월급과 달라요.",
             "앱의 금액은 입력한 근무를 바탕으로 한 예상이에요. 급여 탭의 계산 내역과 '계산 기준 보기'에서 어떻게 계산했는지 볼 수 있어요. "
             "주휴수당은 계약한 근무 시간과 개근 여부에 따라 달라져서 참고용이에요. "
             "실제 임금 문제는 고용노동부 고객상담센터(국번 없이 1350)에 문의할 수 있어요."),
            ("퇴근 후 확인 알림이 오지 않아요.",
             "앱의 설정 탭에서 '퇴근 후 확인 알림'이 켜져 있는지, iPhone 설정 → 알림 → 시급노트에서 '알림 허용'이 켜져 있는지 확인해 주세요. "
             "알림은 예정 근무가 끝나고 10분 뒤에 와요. 이미 확인한 근무에는 오지 않아요."),
            ("시급이 바뀌었어요.",
             "근무지 화면에서 '시급 변경'을 누르고 적용 시작일을 정하면 그날부터 새 시급으로 계산하고, 그 전 근무는 예전 시급 그대로 둬요."),
        ],
    },
    "quote-drawer": {
        "name": "한 줄 서랍",
        "summary": "책에서 만난 좋은 구절을 담아 두고 다시 꺼내 보는 앱",
        "effective": "2026년 12월 21일",
        "stored": "구절, 책 제목·지은이·쪽, 태그, 메모, 별표와 앱 설정(알림 시간 등)",
        "purpose": "서랍 목록과 찾기, 오늘의 구절, 위젯, 아침 알림, 구절 카드를 보여 주는 데에만 쓰입니다.",
        "permissions": (
            "카메라와 사진은 이용자가 '찍기'나 '사진'을 누를 때만 씁니다. 찍거나 고른 사진 속 글자는 "
            "iPhone 안의 Apple 글자 인식 기능으로 기기 안에서만 읽으며, 사진은 앱에 따로 저장하지 않고 어디로도 보내지 않습니다. "
            "구절 카드의 배경으로 고른 사진도 카드 이미지를 만드는 데에만 씁니다. "
            "공유 화면에서 '이미지 저장'을 누르면 사진 앱에 사진을 추가하는 권한을 물을 수 있으며, 이 권한은 저장에만 씁니다. "
            "'붙여넣기'를 누르면 그때 복사해 둔 글을 한 번 읽습니다. "
            "아침 알림은 이용자가 허락한 경우에만 기기 안에서 예약되며 서버를 거치지 않습니다. "
            "백업에서 가져올 때는 이용자가 고른 파일 하나만 읽습니다. 위치, 연락처, 마이크 권한은 요청하지 않습니다."
        ),
        "extra": [
            ("위젯과 잠금 화면",
             "홈 화면이나 잠금 화면에 위젯을 두면 담은 구절이 화면에 보입니다. 잠금 화면 위젯은 휴대폰이 잠겨 있어도 보이므로, "
             "다른 사람에게 보이고 싶지 않은 구절이 있다면 잠금 화면 위젯을 두지 않거나 '별표한 구절만'을 켜 두세요."),
        ],
        "faq": [
            ("구절은 어디에 저장되나요?",
             "이 휴대폰 안에만 저장돼요. 회원가입이 없고, 개발자나 다른 회사의 서버로 보내지 않아요."),
            ("휴대폰을 바꾸면 구절을 옮길 수 있나요?",
             "설정 탭의 '백업 파일 만들기'로 파일을 만들어 두고, 새 휴대폰에서 '백업 파일 가져오기'로 그 파일을 고르면 돼요. "
             "가져오기는 지금 서랍에 합치기만 하고 지우지 않아요. iPhone의 기기 백업으로 새 휴대폰을 설정해도 함께 옮겨질 수 있어요."),
            ("사진에서 글자를 잘 못 읽어요.",
             "책을 평평하게 펴고, 밝은 곳에서 글자가 화면에 크게 오도록 찍어 주세요. 읽은 줄 가운데 담을 줄만 눌러 고르면 되고, "
             "담기 전에 글을 직접 고칠 수도 있어요."),
            ("위젯은 어떻게 넣나요?",
             "홈 화면 빈 곳을 길게 누르고 왼쪽 위 '편집' → '위젯 추가'에서 '한 줄 서랍'을 찾아 크기를 골라요. 잠금 화면에도 둘 수 있어요."),
            ("알림이 오지 않아요.",
             "iPhone 설정 → 알림 → 한 줄 서랍에서 '알림 허용'이 켜져 있는지 확인해 주세요. 앱의 설정 탭에서 알림 시간도 다시 정할 수 있어요."),
            ("앱을 지우면 어떻게 되나요?",
             "담은 구절이 함께 지워져요. 지우기 전에 백업 파일을 만들어 두세요."),
        ],
    },
    "pilsa": {
        "name": "말씀 필사",
        "summary": "하루 한두 절을 천천히 옮겨 쓰는 성경 필사 앱",
        "effective": "2026년 12월 22일",
        "stored": "쓴 절과 쓴 날짜(필사 노트), 필사 방법(따라 치기·종이에 쓰기)과 알림 시간 같은 앱 설정",
        "purpose": "오늘 쓸 구절, 30일 필사 꽃, 필사 노트를 보여 주고 필사 알림을 보내는 데에만 쓰입니다.",
        "permissions": (
            "앱은 이용자가 허락한 경우에만 알림 권한을 씁니다. 필사 알림은 이용자의 기기 안에서 "
            "예약되는 알림이며, 서버를 거치지 않습니다. 알림은 iPhone 설정에서 언제든 끌 수 있습니다. "
            "따라 치기에서 입력한 글은 맞게 썼는지 확인하는 데에만 쓰고 저장하거나 보내지 않습니다. "
            "백업 파일은 iPhone의 공유 화면으로 보내며, 어디에 저장하거나 보낼지는 이용자가 직접 고릅니다. "
            "백업에서 가져올 때는 이용자가 고른 파일 하나만 읽습니다. "
            "그 밖에 카메라, 마이크, 위치, 연락처, 사진 같은 권한은 요청하지 않습니다."
        ),
        "extra": [],
        "faq": [
            ("필사 기록은 어디에 저장되나요?",
             "이 휴대폰 안에만 저장돼요. 회원가입이 없고, 개발자나 다른 회사의 서버로 보내지 않아요."),
            ("따라 치기에서 띄어쓰기가 달라도 되나요?",
             "네. 띄어쓰기와 쉼표 같은 문장부호는 보지 않고 글자만 맞으면 다음 절로 넘어가요. 틀린 글자에는 밑줄이 생겨요."),
            ("손으로 쓰고 싶어요.",
             "필사 화면 위에서 '종이에 쓰기'를 고르면 본문이 큰 글씨로 나와요. 노트에 옮겨 쓴 뒤 '이 절 썼어요'를 누르면 기록돼요."),
            ("알림이 오지 않아요.",
             "iPhone 설정 → 알림 → 말씀 필사에서 '알림 허용'이 켜져 있는지 확인해 주세요. "
             "앱의 설정 탭에서 알림 시간도 다시 정할 수 있어요."),
            ("휴대폰을 바꾸면 기록을 옮길 수 있나요?",
             "설정 탭의 '백업 파일 만들기'로 파일을 만들어 파일 앱이나 iCloud Drive에 저장해 두고, 새 휴대폰에서 "
             "'백업 파일 가져오기'로 그 파일을 고르면 돼요. 가져오기는 지금 기록에 합치기만 하고 지우지 않아요. "
             "iPhone의 기기 백업(iCloud 백업 또는 컴퓨터 백업)으로 새 휴대폰을 설정해도 함께 옮겨질 수 있어요."),
            ("앱을 지우면 어떻게 되나요?",
             "쓴 기록이 함께 지워져요. 지우기 전에 백업 파일을 만들어 두세요."),
            ("어떤 성경 번역을 쓰나요?",
             "개역한글판(1961, 대한성서공회) 본문을 씁니다."),
        ],
    },
}

CSS = """
:root{--bg:#FBF6EA;--card:#fff;--ink:#2B2A26;--sub:#6B675E;--line:#E9E1CF;--accent:#2F6B4F}
@media (prefers-color-scheme:dark){:root{--bg:#1A1915;--card:#24221D;--ink:#F1ECE0;--sub:#B3AC9C;--line:#3A372F;--accent:#8CC5A5}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.75 -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif;word-break:keep-all;-webkit-text-size-adjust:100%}
main{max-width:680px;margin:0 auto;padding:40px 20px 64px}
.app{color:var(--accent);font-weight:700;font-size:15px;margin:0 0 4px}
h1{font-size:28px;line-height:1.35;margin:0 0 8px}
.lead{color:var(--sub);margin:0 0 28px}
section{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px;margin:0 0 14px}
h2{font-size:18px;margin:0 0 6px}
p{margin:0}
p+p{margin-top:8px}
a{color:var(--accent)}
.mail{display:inline-block;margin-top:6px;font-weight:700;font-size:18px}
nav{margin-top:28px;font-size:15px;color:var(--sub)}
nav a{margin-right:14px}
footer{margin-top:24px;font-size:13px;color:var(--sub)}
ul{padding-left:20px;margin:6px 0 0}
"""


def page(title: str, body: str, depth: int) -> str:
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<style>{CSS}</style>
</head>
<body>
<main>
{body}
<footer>© 2026 {escape(DEVELOPER)}</footer>
</main>
</body>
</html>
"""


def sec(h: str, text: str) -> str:
    return f"<section><h2>{escape(h)}</h2><p>{escape(text)}</p></section>"


def privacy(slug: str, a: dict) -> str:
    n = a["name"]
    parts = [
        ("1. 수집하는 정보",
         f"앱은 회원가입이나 로그인을 받지 않습니다. 이용자가 입력한 {a['stored']}은 이용자의 기기 안에만 "
         "저장되며, 개발자나 다른 회사의 서버로 보내지 않습니다. 개발자는 이 정보를 볼 수 없습니다."),
        ("2. 이용 목적", f"기기에 저장된 정보는 {a['purpose']}"),
        ("3. 제3자 제공과 처리 위탁", "없습니다. 앱은 광고, 분석, 추적 도구를 쓰지 않습니다."),
        ("4. 보관과 삭제",
         "정보는 이용자가 앱에서 지우거나 앱을 삭제할 때까지 기기에 남습니다. 앱을 삭제하면 정보도 함께 삭제됩니다. "
         "iPhone의 iCloud 백업을 켜 둔 경우 Apple의 기기 백업에 앱 데이터가 포함될 수 있으며, 이는 Apple의 정책을 따릅니다."),
        ("5. 기기 권한", a["permissions"]),
    ]
    num = 6
    for h, t in a["extra"]:
        parts.append((f"{num}. {h}", t))
        num += 1
    parts.append((f"{num}. 방침의 변경", "방침이 바뀌면 이 페이지에 알리고 시행일을 고칩니다."))
    num += 1
    body = [
        f'<p class="app">{escape(n)}</p>',
        "<h1>개인정보 처리방침</h1>",
        f'<p class="lead">{escape(n)}(이하 \'앱\')은 이용자의 개인정보를 수집하지 않습니다.</p>',
    ]
    body += [sec(h, t) for h, t in parts]
    body.append(
        f'<section><h2>{num}. 문의</h2><p>개인정보에 관한 문의는 아래 이메일로 보내 주세요.</p>'
        f'<a class="mail" href="mailto:{CONTACT}">{CONTACT}</a></section>'
    )
    body.append(f'<p class="lead" style="margin-top:20px">시행일: {escape(a["effective"])}</p>')
    body.append('<nav><a href="../support/">지원·문의</a><a href="../../">다른 앱</a></nav>')
    return page(f"{n} 개인정보 처리방침", "\n".join(body), 2)


def support(slug: str, a: dict) -> str:
    n = a["name"]
    body = [
        f'<p class="app">{escape(n)}</p>',
        "<h1>지원·문의</h1>",
        f'<p class="lead">{escape(a["summary"])}이에요. 궁금한 점이나 고장 난 곳이 있으면 언제든 알려 주세요.</p>',
        f'<section><h2>문의하기</h2><p>이메일로 보내 주시면 보통 사흘 안에 답장드려요. '
        f'쓰시는 iPhone 기종과 iOS 버전을 함께 적어 주시면 더 빨리 도와드릴 수 있어요.</p>'
        f'<a class="mail" href="mailto:{CONTACT}?subject={escape(n)}%20문의">{CONTACT}</a></section>',
    ]
    body += [sec(q, ans) for q, ans in a["faq"]]
    body.append('<nav><a href="../privacy/">개인정보 처리방침</a><a href="../../">다른 앱</a></nav>')
    return page(f"{n} 지원", "\n".join(body), 2)


def index() -> str:
    items = "".join(
        f'<section><h2>{escape(a["name"])}</h2><p>{escape(a["summary"])}</p>'
        f'<p><a href="{slug}/privacy/">개인정보 처리방침</a> · <a href="{slug}/support/">지원·문의</a></p></section>'
        for slug, a in APPS.items()
    )
    body = (
        "<h1>앱 안내</h1>"
        '<p class="lead">개인정보 처리방침과 지원·문의 페이지예요.</p>'
        f"{items}"
        f'<section><h2>문의</h2><a class="mail" href="mailto:{CONTACT}">{CONTACT}</a></section>'
    )
    return page("앱 안내", body, 0)


def main() -> None:
    out = Path(__file__).resolve().parent  # 저장소 맨 위에 바로 만들어요
    (out).mkdir(exist_ok=True)
    (out / "index.html").write_text(index(), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    for slug, a in APPS.items():
        for kind, fn in (("privacy", privacy), ("support", support)):
            d = out / slug / kind
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(fn(slug, a), encoding="utf-8")
    print("done:", out)


if __name__ == "__main__":
    main()
