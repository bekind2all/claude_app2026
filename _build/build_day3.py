import html, re, os

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "")
d1 = open(SITE + "day1.html", encoding="utf-8").read()
head = d1[: d1.find("</style></head>") + len("</style></head>")]
desc = "3일차 프롬프트. 할 일 웹앱에 AI 가이드와 기업마당 공고확인을 붙이고, 하네스로 점검한 뒤 GitHub·Vercel로 배포해 함께 써요."
head = head.replace("1일차 · AI Agent 소스북", "3일차 · AI Agent 소스북")
head = re.sub(r'(name="description" content=")[^"]*', r"\g<1>" + desc, head)
head = re.sub(r'(property="og:description" content=")[^"]*', r"\g<1>" + desc, head)
head = head.replace("/day1.html", "/day3.html")

E = html.escape


def prompt(label, text):
    return f'<div class="prompt"><div class="bar"><span>{E(label)}</span><button type="button">복사</button></div><pre tabindex="0">{E(text.strip())}</pre></div>'


def card(cid, tag, title, body, check=None):
    chk = f'<p class="check"><b>확인</b><span>{check}</span></p>' if check else ""
    return f'<article class="card" id="{cid}"><div class="meta"><span>{E(tag)}</span></div><h3>{E(title)}</h3>{body}{chk}</article>'


def note(t):
    return f'<p class="note">{t}</p>'


def sec(sid, img, dark, small, h2, p, cards):
    th = "thumb dark" if dark else "thumb"
    return (f'<section class="sec" id="{sid}"><div class="sechead"><div class="{th}" style="background-image:url(img/{img})"></div>'
            f'<div><small>{E(small)}</small><h2>{E(h2)}</h2><p>{p}</p></div></div><div class="grid">{"".join(cards)}</div></section>')


secs = []

secs.append(sec("s1", "s4-agent.webp", True, "6차시 · 오전", "할 일 앱을 만들어 주소로 함께 쓰기",
    "만들기 → 하네스로 점검 → GitHub에 보관 → Vercel로 배포 → 기능 추가 → 푸시하면 자동 배포 → 동료 초대. 한 앱으로 끝까지 가요.", [
    card("c0", "시작 전", "GitHub 로그인 준비",
         note("GitHub 계정이 없으면 github.com에서 먼저 만들어요. 로그인은 내가 직접 해요.") +
         prompt("GitHub CLI 확인", "이 PC에 GitHub CLI(gh)가 있는지 확인하고, 없으면 설치해 줘. 설치가 끝나면 내가 직접 로그인할 수 있게 gh auth login 순서만 알려 줘."),
         "회사 네트워크에서 설치가 막히면 멈추고 알려 달라고 해요."),
    card("c1", "1", "할 일 기록 웹앱",
         prompt("만들기", """할 일을 입력하면 기록되는 웹앱을 to-do-list-app 폴더에 만들어 줘.
- 만들 도구: html 웹앱 (나중에 Vercel에 올릴 수 있게)
- 입력: 할 일, 마감일, 우선순위(높음·보통·낮음), 분류
- 목록: 진행 중·완료·전체, 마감일 순, 기한 지난 일은 빨간색
- 기록은 이 브라우저에 저장
- 다 만들면 내 PC에서 실행하고 주소를 알려 줘."""),
         "새로고침해도 할 일이 남는지 봐요. 다른 브라우저에서 안 보이는 건 정상이에요(이 브라우저에만 저장)."),
    card("c2", "2", "AI 가이드 버튼 붙이기",
         prompt("AI 기능", """할 일마다 [AI 가이드] 버튼을 붙여 줘. 누르면 Claude가 그 일을 끝내는 단계 3~6개, 끝났다는 기준, 주의할 점을 보여 줘.
- AI 호출은 api 폴더의 서버 함수에서만 하고, 키는 환경 변수 ANTHROPIC_API_KEY에서만 읽어
- 키가 없으면 '키가 아직 등록되지 않았어요'라고 보여 줘"""),
         "지금은 키가 없으니 안내 문구가 나오면 성공이에요. 키는 4번 배포 뒤에 넣어요."),
    card("c3", "하네스", "어제 5가지로 다시 맡기기",
         note("어제 4차시의 무엇을·언제·어떻게·무엇으로·어디까지 그대로예요. 오늘은 <b>[어디까지]</b>가 키와 공개 범위를 지켜요.") +
         prompt("하네스 점검", """방금 만든 할 일 앱을 아래 기준으로 점검하고 고쳐 줘.
[무엇을] 팀원이 아침에 오늘 할 일과 실행 순서를 3분 안에 보는 앱
[언제] AI 가이드는 내가 버튼을 누를 때만 부르기
[어떻게] 할 일 입력 → 목록 → AI 가이드 → 공고확인 순서의 화면
[무엇으로] 내가 입력한 할 일, Claude API, 기업마당 API만
[어디까지]
- 키는 서버 함수와 Vercel 환경 변수에만. 화면 코드와 GitHub에는 넣지 마
- 모르는 금액·기관·조항은 지어내지 말고 [확인 필요]로
- 불러오지 못하면 가짜 내용 대신 오류 문구로
- 배포·초대처럼 밖으로 나가는 일은 하기 전에 나에게 물어봐"""),
         "고친 곳 목록이 나오는지, 화면 코드(index.html)에 키 이름 말고 키 값이 없는지 봐요."),
    card("c4", "3", "GitHub 저장소에 올리기",
         prompt("저장소 만들기", "이 폴더를 GitHub에 to-do-list-app 이름의 Private 저장소로 만들어 커밋하고 올려 줘. .env처럼 키가 들어갈 파일은 빼고, 올린 파일 목록을 보여 줘. 로그인이 필요하면 멈추고 알려 줘."),
         "저장소 이름에는 띄어쓰기를 못 써요. 'to-do-list app' 대신 to-do-list-app."),
    card("c5", "4", "Vercel 배포 + 키 입력 링크",
         prompt("배포", "이 GitHub 저장소를 Vercel에 연결해서 배포하고, 푸시하면 자동으로 다시 배포되게 해 줘. 다 되면 앱 주소와, ANTHROPIC_API_KEY를 넣을 Vercel 환경 변수 화면 링크를 알려 줘. 키 값은 내가 직접 넣을게.") +
         note("링크 모양: vercel.com/[내 팀]/to-do-list-app/settings/environment-variables<br>키를 넣고 나서 <b>\"다시 배포해 줘\"</b> 한 줄을 꼭 보내요. 넣기만 하면 반영되지 않아요."),
         "휴대폰으로 주소를 열고 AI 가이드를 눌러 실제 단계가 나오는지 봐요."),
    card("c6", "5", "기업마당 공고확인 버튼",
         note("기업마당 키는 bizinfo.go.kr → 활용정보 → 정책정보 개방 → API 사용 신청에서 <b>미리</b> 받아 둬요.") +
         prompt("공고확인", """화면 위에 [공고확인] 버튼을 만들어 줘. 누르면 기업마당 지원사업정보 API로 최신 공고를 보여 줘.
- 규격: https://www.bizinfo.go.kr/apiDetail.do?id=bizinfoApi
- 키는 환경 변수 BIZINFO_API_KEY에서 서버 함수로만 읽기
- 분야·지역 고르기, 접수 중인 공고만, 마감 빠른 순
- 공고명을 누르면 기업마당 원문, 공고마다 [할 일로 추가](마감일 = 신청 마감일)"""),
         "Vercel 환경 변수에 BIZINFO_API_KEY도 넣어요. 신청기간이 '예산 소진시까지'처럼 날짜가 없는 공고도 있어요."),
    card("c7", "6", "푸시하면 자동 배포",
         prompt("푸시", "바꾼 내용을 커밋하고 푸시해 줘. 푸시 전에 키처럼 보이는 문자열이 코드에 없는지 확인하고, 푸시 후 Vercel 새 배포가 끝나면 주소에서 공고확인이 되는지 알려 줘."),
         "배포 명령 없이 푸시만 했는데 사이트가 바뀌면 성공이에요."),
    card("c8", "7", "동료 초대",
         prompt("초대", "이 저장소에 [동료 GitHub 아이디]를 협업자(Write 권한)로 초대해 줘. 보내기 전에 누구를 어떤 권한으로 초대하는지 보여 주고 내 확인을 받아."),
         "이메일로는 계정을 못 찾을 때가 많아요. GitHub 아이디로 초대해요. 동료가 메일에서 수락해야 끝나요."),
]))

nav = ('<div class="issue">3일차 · 12/18 금</div>'
       '<a class="nav" href="#s1">6차시 · 할 일 앱</a><a class="nav" href="#c3">│ 하네스 점검</a>'
       '<a class="nav" href="#c4">│ GitHub·Vercel</a><a class="nav" href="#c6">│ 기업마당 공고</a><a class="nav" href="#c8">│ 동료 초대</a>')

nprompt = len(re.findall(r'<button type="button">복사</button>', "".join(secs)))
body = ('<body><a class="sig" href="https://sourcebook.feelyoworks.kr/" target="_blank" rel="noopener">오늘AI<span>|</span>feelyoworks</a>'
        '<aside class="side"><a class="brand" href="index.html"><span class="mark"></span>AI Agent 소스북</a>'
        '<div class="grp"><div class="issue">과정 · 2026.12.16–18</div><a class="nav" href="index.html">과정 안내</a>'
        '<div class="issue">1일차 · 12/16 수</div><a class="nav" href="day1.html">에이전트와 스킬 만들기</a>'
        '<div class="issue">2일차 · 12/17 목</div><a class="nav" href="day2.html">도구 연결과 업무 앱</a>'
        + nav +
        '<a class="nav" href="resources.html">참고자료·공유자료</a></div>'
        '<div class="foot">한국표준협회 · 비개발자를 위한 나만의 AI Agent 완성<br>회사 자료는 기밀을 지운 복사본으로만 써요.</div></aside>'
        '<main id="top"><div class="wrap"><div class="hero"><div><div class="kicker">3일차 · 2026.12.18 금</div>'
        '<h1><span style="font-weight:300">만든 앱을</span><br>배포하고 함께 쓰기</h1>'
        '<p class="lead">할 일 앱 하나로 AI 기능, 공공 API, GitHub, Vercel 배포, 동료 초대까지 이어 가요. [복사]를 눌러 Code 탭에 붙여 넣어요.</p>'
        f'<div class="stats"><a class="stat" href="#s1"><div>프롬프트</div><b>{nprompt}개</b></a><a class="stat" href="#c3"><div>하네스</div><b>5가지</b></a><a class="stat" href="#c5"><div>결과물</div><b>앱 주소</b></a></div></div>'
        '<div class="heroimg" role="img" aria-label=""></div></div>'
        + "".join(secs) +
        '<footer><a href="day2.html">← 2일차</a><a href="#top">맨 위로 ↑</a></footer></div></main>')
script = d1[d1.find("<script>"):]
open(SITE + "day3.html", "w", encoding="utf-8").write(head + body + script)
print("prompts", nprompt)
