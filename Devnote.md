# Development Note — LinkedIn Shareable Version

**Project:** Personal Landing Page (plsullivan.web.unc.edu clone) — LinkedIn 공유용 복제본
**Date:** 2026-04-09
**Performer:** Claude Code (Opus 4)
**Persona:** Alex Kim (가상 인물 — 실제 개인정보 보호 목적)
**Requester:** Jisung Jung

---

## 1. Task Overview

LinkedIn 프로필(https://www.linkedin.com/in/mrvn-jung/) 정보를 기반으로,
UNC 교수 Patricia Sullivan의 개인 홈페이지(https://plsullivan.web.unc.edu/)와
동일한 디자인의 개인 랜딩페이지를 제작.
GitHub Pages 또는 Azure Static Web Apps 호스팅 예정.

---

## 2. Development Timeline

### Phase 1 — 리서치 & 분석

| Step | Action | Detail |
|------|--------|--------|
| 1-1 | 레퍼런스 사이트 스크래핑 | `WebFetch`로 plsullivan.web.unc.edu 페이지 구조, 섹션, 색상, 폰트 파악 |
| 1-2 | 브라우저 실시간 확인 | Chrome MCP로 레퍼런스 사이트 직접 열어 스크린샷 캡처 |
| 1-3 | CSS 정밀 측정 | `javascript_tool`로 `getComputedStyle()` 호출하여 주요 요소별 정확한 수치 추출 |
| 1-4 | LinkedIn 프로필 수집 | `WebFetch`로 공개 프로필 정보 수집 (이름, 학력, 자격증, 경력, 언어, 봉사활동 등) |

**추출한 핵심 디자인 스펙:**
- Body background: `#5e5e5e` (gray)
- Content box: `960px` white, centered
- Font: `Open Sans`, 14px, line-height 24px
- Title: 26px bold, color `#444`
- Subtitle: 13px, color `#757575`
- Link color: `#21759b`
- Nav items: 12px uppercase, `font-weight: 400` (현재 페이지만 `700`)
- Nav LI spacing: `margin-right: 40px`, `line-height: 44px`
- Nav border: `1px solid #ededed`
- Page container: `padding: 0 40px`
- Profile image: `float: right`, `margin: 12px 0 12px 24px`

### Phase 2 — 초기 구현 (Single Page)

| Step | Action | Detail |
|------|--------|--------|
| 2-1 | 프로젝트 폴더 생성 | `C:\Users\escom365\바탕 화면\jisung-jung-homepage\` |
| 2-2 | index.html 작성 | 모든 섹션(About, Experience, Education, Certifications, Volunteer, Contact)을 한 페이지에 배치 |
| 2-3 | style.css 작성 | 레퍼런스 사이트에서 추출한 CSS 값 적용 |
| 2-4 | 프로필 사진 placeholder | SVG inline data URI로 "Your Photo Here" placeholder 삽입 |
| 2-5 | 로컬 프리뷰 | Python `http.server`로 localhost:3456 서버 기동, 브라우저에서 확인 |
| 2-6 | 호스팅 준비 파일 | `.gitignore`, `README.md` (GitHub Pages / Azure 배포 가이드 포함) 생성 |

### Phase 3 — 피드백 반영 (Comment #1)

**받은 피드백 3건:**
1. 네비게이션 바 스타일이 레퍼런스와 다름
2. 네비게이션 클릭 시 `#anchor`가 아닌 별도 페이지로 이동해야 함
3. 모든 콘텐츠가 한 페이지에 있으면 안 됨 — 레퍼런스처럼 페이지별 분리 필요

| Step | Action | Detail |
|------|--------|--------|
| 3-1 | 멀티페이지 분리 | `index.html`(Home/About만), `experience.html`, `education.html`, `certifications.html`, `resume.html`, `contact.html` 총 6페이지 생성 |
| 3-2 | 공통 헤더/네비/푸터 | 모든 페이지에 동일한 header + nav + footer 구조 삽입, `current-menu-item` 클래스로 현재 페이지 표시 |
| 3-3 | Nav 스타일 수정 | `li`를 `inline-block` + `margin-right: 40px`, `a`를 `line-height: 44px` + `font-weight: 400`으로 변경 |

### Phase 4 — 피드백 반영 (Comment #2)

**받은 피드백:**
- 네비게이션 바의 위치(location)가 레퍼런스와 불일치
- 상하좌우 간격, border 직선 길이가 다름

| Step | Action | Detail |
|------|--------|--------|
| 4-1 | 정밀 재측정 | `javascript_tool`로 레퍼런스의 `getBoundingClientRect()` + `getComputedStyle()` 전수 측정 |
| 4-2 | 레이아웃 구조 변경 | 패딩/마진 체계를 레퍼런스와 동일하게 재설계 |
| 4-3 | 반응형 코드 업데이트 | 모바일 breakpoint도 새 구조에 맞게 수정 |

**핵심 수정 사항:**

| 속성 | 수정 전 (틀림) | 수정 후 (레퍼런스 일치) |
|------|---------------|----------------------|
| `.site-container` | `max-width: 960px` | `max-width: 1040px; padding: 0 40px` |
| `.site-header` | `padding: 24px 40px` | `padding: 24px 0` |
| `.site-nav` | `margin: 0 40px` | `margin: 24px 0 0` |
| `.site-content` | `padding: 0 40px 24px` | `margin: 24px 0 0` |
| `.site-footer` | `padding: 16px 40px` | `padding: 16px 0` |

**근본 원인:** 레퍼런스는 최상위 컨테이너(`#page`)에 `padding: 0 40px`을 한 번만 주고 하위 요소에는 좌우 패딩/마진을 주지 않음. 초기 구현에서는 각 요소(.header, .nav, .content, .footer)에 개별적으로 `padding: 0 40px` 또는 `margin: 0 40px`을 줬기 때문에 nav border 라인이 콘텐츠 폭보다 짧아지는 문제 발생.

---

## 3. Final File Structure

```
jisung-jung-homepage/
├── index.html            ← HOME (About 섹션만)
├── experience.html       ← EXPERIENCE + Volunteer
├── education.html        ← EDUCATION + Awards
├── certifications.html   ← CERTIFICATIONS + Languages
├── resume.html           ← RESUME (PDF 다운로드 링크)
├── contact.html          ← CONTACT (LinkedIn, GitHub, Portfolio)
├── style.css             ← 공통 스타일시트
├── .gitignore
├── README.md             ← 배포 가이드
└── Devnote.md            ← 이 파일
```

---

## 4. 향후 유의사항

### 4-1. CSS 레이아웃: 패딩/마진 계층 구조를 먼저 파악할 것

레퍼런스 사이트를 클론할 때 **개별 요소의 스타일만 보면 안 된다.**
상위 → 하위로 어떤 요소가 좌우 인셋을 담당하는지 계층 구조를 먼저 파악해야 한다.
이번 케이스에서 `#page { padding: 0 40px }`이 전체 좌우 간격의 근원이었는데,
이걸 놓치고 하위 요소마다 40px을 반복 적용해서 nav border가 짧아지는 문제가 발생했다.

> **원칙:** "누가 좌우 padding을 소유하는가?"를 최상위부터 추적한 뒤 구현.

### 4-2. 레퍼런스 비교 시 "큰 그림 → 세부"가 아닌 "정확한 수치"로 시작할 것

Phase 2에서 "대략 비슷하게" 만들었을 때는 문제가 없어 보였지만,
실제로 나란히 놓으면 border 길이, 요소 정렬이 미세하게 어긋남.
처음부터 `getBoundingClientRect()`와 `getComputedStyle()`로 정밀 측정했으면
Phase 3~4의 반복 수정을 줄일 수 있었다.

> **원칙:** 디자인 클론은 "눈대중"이 아닌 "픽셀 단위 측정"부터.

### 4-3. Single Page vs Multi Page 구조는 사전에 결정할 것

초기에 모든 콘텐츠를 `index.html` 하나에 `#anchor`로 넣었다가
피드백 후 6개 파일로 분리하면서 공통 header/nav/footer를 6번 복붙해야 했다.
레퍼런스 사이트가 별도 URL(/data/, /teaching/ 등)을 사용한다는 점을
초기 분석 단계에서 캐치하고 구조를 결정했어야 했다.

> **원칙:** 네비게이션 링크의 href가 앵커(#)인지 별도 경로(/)인지를 초기에 확인.

### 4-4. 공통 템플릿 반복의 유지보수 문제

현재 6개 HTML 파일에 동일한 header/nav/footer가 복사되어 있다.
추후 네비게이션 항목 추가나 디자인 변경 시 6개 파일 모두 수정해야 한다.
향후 개선 시 다음 방법 중 하나를 고려:
- **SSG(Static Site Generator):** Jekyll, Hugo, 11ty 등으로 layout 템플릿화
- **JS include:** 공통 부분을 JS로 동적 삽입
- **Server-side:** Azure Functions 등으로 서버 렌더링

### 4-5. 프로필 사진은 별도 준비 필요

현재 SVG placeholder가 들어 있음. 배포 전 반드시:
- 실제 프로필 사진 파일(`profile.jpg`)을 폴더에 추가
- `index.html`의 `<img src="data:image/svg+xml...">` 을 `<img src="profile.jpg">`로 교체
- 권장 크기: 220x280px 이상, 비율 유지

### 4-6. Resume PDF도 별도 준비 필요

`resume.html`에서 `resume.pdf` 링크가 있지만 실제 파일은 아직 없음.
배포 전 PDF 파일을 프로젝트 루트에 추가해야 함.

---

## 5. Tools & Methods Used by Claude Code

| Tool | Purpose |
|------|---------|
| `WebFetch` | LinkedIn 프로필 / 레퍼런스 사이트 원격 스크래핑 |
| `Chrome MCP (navigate, screenshot, javascript_tool)` | 브라우저 실시간 조작, CSS 정밀 측정, 스크린샷 |
| `Computer Use (screenshot, zoom, switch_display)` | 듀얼 모니터 환경에서 렌더링 결과 확인 |
| `Write` | HTML/CSS 파일 생성 |
| `Edit` | CSS 부분 수정 |
| `Read` | 기존 파일 내용 확인 후 수정 |
| `Bash` | 폴더 생성, Python HTTP 서버 기동, 브라우저 오픈 |

---

### Phase 5 — Resume DOCX/PDF 생성

**목표:** 첨부된 CV 템플릿 이미지와 동일한 포맷의 이력서를 DOCX + PDF로 생성하고, Contact 페이지에서 다운로드 가능하게 연결.

| Step | Action | Detail |
|------|--------|--------|
| 5-1 | `generate_resume.py` 작성 | `python-docx` 라이브러리로 DOCX 생성 스크립트 작성 |
| 5-2 | 섹션 구성 | Header, Experience Summary, Professional Experience (3개 포지션), Technical Skills (4개 카테고리), Selected Projects, Education |
| 5-3 | 페이지 설정 | Times New Roman 10pt, 마진 1.27cm(상하) / 1.78cm(좌우), 1페이지 내 수용 |
| 5-4 | 섹션 헤더 스타일 | Bold 11pt + 파란색(`#2E5090`) 하단 테두리선 |
| 5-5 | PDF 변환 | `docx2pdf` (MS Word COM 자동화)로 DOCX → PDF 변환 |
| 5-6 | Contact 페이지 연결 | `contact.html`의 "Download Resume (PDF)" 링크를 `resume.pdf`로 연결 |

### Phase 6 — Resume 피드백 반영 (4건)

**받은 피드백:**
1. LinkedIn에 하이퍼링크가 없음
2. Experience, Projects, Education 섹션의 날짜가 오른쪽 맞춤/이탤릭 아님
3. Education 섹션에 "Month Year" 리터럴 텍스트가 그대로 있음
4. Company, City/State 부분이 이탤릭이 아님

| Step | Action | Detail |
|------|--------|--------|
| 6-1 | LinkedIn 하이퍼링크 추가 | `add_hyperlink()` 함수 구현 — XML 직접 생성 방식으로 `<w:hyperlink>` 삽입, `r:id` 관계 설정 |
| 6-2 | 날짜 이탤릭 + 오른쪽 맞춤 | `add_position()`, `add_project()`, `add_education()` 함수에서 날짜 run에 `italic=True` 적용, 탭 스톱으로 우측 정렬 |
| 6-3 | Education 날짜 수정 | "Month Year" → 가상 날짜 ("Aug 2016 - May 2018", "Sep 2012 - Jun 2016") |
| 6-4 | Company/City 이탤릭 | `add_position()` 함수의 company_italic run에 `italic=True` 적용 |

### Phase 7 — 탭 스톱 간격 수정

**받은 피드백:**
- 날짜 텍스트와 오른쪽 끝 사이에 불필요한 공백이 너무 많음

**원인 분석:**
- 페이지 콘텐츠 폭: 8.5" - 0.7"(좌) - 0.7"(우) = **7.1 inches**
- 탭 스톱이 `Inches(6.1)`로 설정되어 있어 오른쪽에 **1 inch 여백**이 발생

| Step | Action | Detail |
|------|--------|--------|
| 7-1 | 탭 스톱 수정 | `add_position()`, `add_project()`, `add_education()` 3개 함수의 탭 스톱을 `Inches(6.1)` → `Inches(7.1)`로 변경 |
| 7-2 | DOCX 재생성 | `python generate_resume.py` 실행 |
| 7-3 | PDF 재생성 | `docx2pdf` 로 resume.docx → resume.pdf 재변환 |
| 7-4 | 결과 확인 | Chrome에서 PDF 열어 날짜가 오른쪽 끝에 맞춰진 것 확인 완료 |

**최종 결과:**
- `resume.docx` (37KB) — 1페이지 이력서, 모든 서식 적용
- `resume.pdf` (170KB) — Word COM 변환, 원본과 동일 레이아웃

---

## 6. 향후 유의사항 (추가)

### 6-1. python-docx 하이퍼링크는 XML 직접 생성 필요

`python-docx`는 하이퍼링크를 직접 지원하지 않아 `parse_xml()`로 `<w:hyperlink>` 요소를 수동 생성해야 한다.
`part.relate_to(url, RELATIONSHIP_TYPE, is_external=True)`로 관계 ID를 먼저 생성한 후 XML에 `r:id`로 참조.

> **원칙:** python-docx에서 지원하지 않는 기능은 OOXML 스펙을 직접 참조하여 XML 생성.

### 6-2. 탭 스톱 위치 = 콘텐츠 폭

오른쪽 정렬 탭 스톱은 **페이지 폭 - 좌측 마진 - 우측 마진**으로 계산해야 한다.
마진 0.7"인 Letter 용지(8.5")에서는 `Inches(7.1)`이 정확한 값.
`Inches(6.1)`처럼 임의 값을 넣으면 오른쪽에 빈 공간이 생긴다.

> **원칙:** 탭 스톱 위치는 항상 페이지 레이아웃 수치로부터 역산.

### 6-3. docx2pdf는 Windows + MS Word 필수

`docx2pdf`는 MS Word의 COM 인터페이스를 사용하여 변환한다.
LibreOffice의 `soffice --convert-to pdf`는 이 환경에서 `AF_UNIX` 소켓 오류 발생.
Windows 환경에서는 `docx2pdf`가 가장 안정적인 선택.

> **원칙:** PDF 변환은 환경에 설치된 오피스 제품에 맞는 도구 선택.

---

## 7. Final File Structure (Updated)

```
jisung-jung-homepage-linkedin/
├── .claude/              ← Claude 설정
├── index.html            ← HOME (Experience Summary)
├── experience.html       ← PROFESSIONAL EXPERIENCE
├── skills.html           ← TECHNICAL SKILLS + Certifications
├── projects.html         ← SELECTED PROJECTS
├── education.html        ← EDUCATION
├── contact.html          ← CONTACT (Resume PDF 다운로드 링크 포함)
├── style.css             ← 공통 스타일시트
├── generate_resume.py    ← DOCX 생성 스크립트 (python-docx)
├── resume.docx           ← 생성된 이력서 (Word)
├── resume.pdf            ← 변환된 이력서 (PDF)
├── .gitignore
├── README.md             ← 배포 가이드
└── Devnote.md            ← 이 파일
```

---

## 8. Pending Items (TODO)

- [ ] 실제 프로필 사진 추가 (`profile.jpg`)
- [x] ~~Resume PDF 추가 (`resume.pdf`)~~ — Phase 5에서 완료
- [ ] Experience 섹션 상세 내용 보강 (LinkedIn 공개 정보 제한적이었음)
- [ ] GitHub Pages 또는 Azure Static Web Apps 배포
- [ ] (선택) SSG 도입으로 공통 템플릿 유지보수 개선
- [ ] (선택) 다크모드, 애니메이션 등 추가 기능
