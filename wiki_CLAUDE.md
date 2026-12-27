# CLAUDE.md — wiki_27 운영 지침

이 볼트(`27년/wiki/wiki_27`)는 CSP의 개인·업무 정본 지식위키입니다. 모든 AI 에이전트(Claudian, Claude Code, Antigravity)는 작업 시작 시 아래 규칙을 따릅니다.

## 1. 세션 시작 로드 순서
1. `10_Core/preferences.md` — 작업·응답 선호 규칙
2. `10_Core/profile.md` — 사용자 맥락
3. `10_Core/CSP_AI_Collaboration_Protocol.md` — AI 협업 프로토콜
4. `20_Wiki/HOME.md` — 현재 위키 지도 및 활성 MOC

## 2. 폴더 구조 및 역할 (원문 · 추출 · 확정 분리)
- `10_Core/` : 정본 프로필·원칙 (수정 시 사용자 확인 필수)
- `00_Inbox/` : 주간/일간 수집 요약 대기열 (AI가 초안을 올리고, 사용자 승인 후 `20_Wiki/`로 편입)
- `20_Wiki/` : 확정된 지식 (4대 MOC + 원자적 개념 노트 + 판례/행정해석 노트)
- `30_Sources/` : Google Drive 원본(Docs/Slides/PDF/DOCX)에 대한 1장짜리 색인 노트 (`drive_url` 포함, 원본 복제 금지) + `_manifest.json` (색인 캐시·결번 레지스트리)
- `_ci/` : 무결성 검증 스크립트 (`wiki_lint.py` — 유령 링크·스키마·편수·ASCII 파일명 검사)

## 3. 활성 4대 주제 축 (MOC)
1. `[[MOC_Labor_Law_Precedents]]` — 노동법 최신 법령, 도급법·노동조합법 판례, 고용노동부 행정해석, 퇴직연금
2. `[[MOC_HR_AX_Agent_System]]` — PRI HR AX, TOM/SDM, EX-OI 전략, 조직심리, 멀티 에이전트, Orkes
3. `[[MOC_AI_Ecosystem_Trends]]` — 모델 하네스, 하이브리드 비용 최적화, 메타-하네스, 데일리 브리핑
4. `[[MOC_Personal_Strategy_Philosophy]]` — AI 시대 1인 사업, 취향과 판단, 조건·구조 설계, 지식 자산화 원칙

> **제외 주제:** `Autonomous Factory` 관련 문서는 이 위키에 편입하지 않습니다.

## 4. 작성·편집 규칙 (`1st_brain` 회고 기반)
- **유령 링크 금지:** 실제로 생성하지 않은 문서를 `` `[[링크]]` ``로 걸지 않습니다.
- **소량 증류 원칙:** 원문 전체를 덤프하지 말고, 핵심 요약·결정사항·연결 고리만 원자 단위로 추출합니다.
- **노동법 신규 케이스:** 반드시 `[[Template_Labor_Case_Note]]` 규격(사건번호·선고일·관련 조문·쟁점·요지·실무 영향)을 따릅니다.
- **원본 보존:** Google Drive 원본 문서를 수정하거나 마크다운으로 덮어쓰지 않습니다.
- **CI 검증 게이트:** `20_Wiki/`·`30_Sources/` 갱신 후에는 `_ci/wiki_lint.py`로 링크·스키마·`_manifest.json`·`HOME`/`MAP` 편수 정합성을 확인합니다.
