---
title: "wiki_27 상태 대시보드 (실시간 질의)"
tags: [dashboard, status, wiki-health]
updated: "2026-12-27"
author: "Claude (Claudian)"
requested_by: "CSP"
---

# wiki_27 상태 대시보드

이 노트는 **사진이 아니라 계기판**입니다. [[MAP_wiki_27_현재지도_20261225]]는 특정 날짜에 찍은 지도라서 시간이 지나면 낡습니다. 반면 이 노트의 표들은 "머리말이 이런 값인 노트", "최근에 바뀐 파일" 같은 조건을 옵시디언에 걸어 둔 질의입니다. 파일이 추가되거나 머리말이 바뀌면 옵시디언이 목록을 스스로 다시 계산하므로, 별도로 갱신 작업을 돌릴 필요가 없습니다.

이 방식을 고른 이유는 두 가지입니다. 첫째, 볼트에는 Dataview 플러그인이 설치되어 있지 않고, 옵시디언 코어 기능인 Bases만 켜져 있습니다. 둘째, Bases로 만든 `.base` 파일은 위키 린터가 링크 대상으로 인식하지 못해서 깨진 링크로 잡힙니다. 그래서 이 노트 안에 `base` 코드 블록을 직접 넣는 방식을 택했습니다.

읽는 법을 하나 짚어 두면, 아래 표의 "최근 수정" 항목은 구글 드라이브 동기화 시각을 포함합니다. 드라이브가 파일을 다시 올리면 내용이 같아도 수정 시각이 바뀌므로, 이 목록에는 실제 편집이 아닌 항목이 섞일 수 있습니다.

## 1. 폴더별 편수

각 폴더 묶음의 머리글에서 편수를 바로 읽을 수 있습니다. [[HOME]]에 적힌 숫자와 어긋나면, 그 시점에 HOME을 고쳐야 한다는 신호로 보시면 됩니다.

```base
filters:
  and:
    - 'file.ext == "md"'
    - or:
        - file.inFolder("00_Inbox")
        - file.inFolder("10_Core")
        - file.inFolder("20_Wiki")
        - file.inFolder("30_Sources")
views:
  - type: table
    name: "폴더별 편수"
    groupBy:
      property: file.folder
      direction: ASC
    order:
      - file.name
      - file.mtime
    summaries:
      file.name: Unique
```

## 2. 최근 변경

24시간 안에 수정된 노트를 최신순으로 보여 줍니다. 7일 목록은 이번 주에 무엇이 움직였는지 한눈에 보기 위한 것입니다.

```base
filters:
  and:
    - 'file.ext == "md"'
views:
  - type: table
    name: "최근 24시간"
    filters:
      and:
        - 'file.mtime > now() - "1 day"'
    sort:
      - property: file.mtime
        direction: DESC
    order:
      - file.name
      - file.folder
      - file.mtime
    limit: 30
  - type: table
    name: "최근 7일"
    filters:
      and:
        - 'file.mtime > now() - "7 days"'
    sort:
      - property: file.mtime
        direction: DESC
    order:
      - file.name
      - file.folder
      - file.mtime
    limit: 60
```

## 3. 메타데이터 완성도 (20_Wiki)

위키 노트가 프로토콜이 요구하는 머리말을 갖추었는지 봅니다. `author`는 작성자를 기록하기 위해 이번에 도입한 항목이고, `requested_by`는 요청자입니다. 첫 번째 표는 작성자가 채워진 노트 수를 합계로 보여 주고, 두 번째 표는 누락된 노트만 골라 줍니다. 누락 목록은 백필 대기열이라서, 작성자를 확인해 주시기 전까지는 빨간 항목이 많이 보이는 것이 정상입니다.

```base
filters:
  and:
    - file.inFolder("20_Wiki")
    - 'file.ext == "md"'
formulas:
  author_ok: 'if(author, "✅", "❌")'
  requested_ok: 'if(requested_by, "✅", "❌")'
  updated_ok: 'if(updated, "✅", "❌")'
properties:
  formula.author_ok:
    displayName: "작성자"
  formula.requested_ok:
    displayName: "요청자"
  formula.updated_ok:
    displayName: "갱신일"
views:
  - type: table
    name: "작성자 기록 현황"
    order:
      - file.name
      - note.author
      - formula.author_ok
      - formula.requested_ok
      - formula.updated_ok
    summaries:
      note.author: Filled
  - type: table
    name: "작성자 누락 목록 (백필 대기)"
    filters:
      and:
        - 'formula.author_ok == "❌"'
    order:
      - file.name
      - formula.author_ok
      - formula.requested_ok
      - formula.updated_ok
```

## 4. 00_Inbox 대기 항목

인박스에 쌓여 아직 정리되지 않은 노트입니다. 여기 있는 항목은 아직 위키로 편입되지 않았다는 뜻이므로, 비워지는 것이 건강한 상태입니다.

```base
filters:
  and:
    - file.inFolder("00_Inbox")
    - 'file.ext == "md"'
views:
  - type: table
    name: "인박스 대기"
    sort:
      - property: file.mtime
        direction: DESC
    order:
      - file.name
      - status
      - doc_type
      - file.mtime
```

## 5. 구글 문서 바로가기

`.gdoc` 원본을 옵시디언에서 열 수 있도록 감싼 래퍼 노트만 모아 봅니다. 원본 `.gdoc` 파일은 수정하지 않는 것이 원칙이므로, 이 표는 래퍼의 상태와 구글 문서 링크를 확인하는 용도입니다.

```base
filters:
  and:
    - file.hasTag("gdoc-shortcut")
views:
  - type: table
    name: "바로가기 래퍼"
    order:
      - file.name
      - status
      - drive_url
```

## 6. 노동 노트: 사규 반영 대기

상태가 `사규반영필요`인 노동 판례·지침 노트입니다. 각 노트의 `effective_date`(시행일)로부터 며칠이 지났는지를 보여 줍니다. 시행일이 이미 지났는데 사규가 아직 반영되지 않았다면, 그 노트가 가장 먼저 처리해야 할 항목입니다. 시행일은 본문을 확인한 뒤 2026-12-27에 머리말로 옮겼습니다.

```base
filters:
  and:
    - 'status == "사규반영필요"'
formulas:
  days_since_effective: 'if(effective_date, (now() - date(effective_date)).days, "")'
properties:
  formula.days_since_effective:
    displayName: "시행 후 경과일"
views:
  - type: table
    name: "사규 반영 대기"
    sort:
      - property: effective_date
        direction: ASC
    order:
      - file.name
      - law_area
      - effective_date
      - formula.days_since_effective
      - status
```

## 7. 수동 점검 기록 (자동 아님)

린터는 옵시디언 밖에서 돌아가므로, 아래 기록은 사람이 점검한 시점을 직접 적는 곳입니다. 표의 숫자는 실시간이 아니라 그때의 스냅샷입니다.

| 점검일     | 방법                                                    | 결과                                                         |
| ---------- | ------------------------------------------------------- | ------------------------------------------------------------ |
| 2026-12-27 | 린터 한글 정규화 사본(`/tmp`, 원본 미수정)              | 오류 0, 경고 2 (환영 노트의 기본 링크, `SRC_05` 금지어 힌트) |
| 2026-12-27 | 린터 원본(`_ci/wiki_lint.py`)에 NFC 정규화 적용 후 실행 | 오류 0 (이전 96건은 자모 분리 문제였음), 경고 2 (위와 동일)  |

## 8. 다음 단계 (진행 현황)

첫째, 노동 노트 3편에 `effective_date`를 추가했습니다(노조법 판례 2026-03-10, 공공부문 도급 지침 2026-09-09, 포괄임금 지침 2026-04-08). 이제 6번 표가 시행일 경과일을 직접 보여 줍니다. 둘째, `_ci/wiki_lint.py` 원본에 NFC 정규화를 넣었습니다. 수정 전 원본은 `/tmp/wikilint_backup/`에 보관했습니다. 셋째, 작성자 백필은 아직 진행하지 못했습니다. 누가 어느 노트를 썼는지는 추정할 수 없어서, 노트별 작성자를 알려 주셔야 3번 표의 빨간 항목을 줄일 수 있습니다.

이 노트는 Bases 기본 기능만 쓰므로 플러그인 설치는 필요 없습니다. 다만 제가 옵시디언 화면에서 직접 열어 확인한 것은 아니므로, 처음 열었을 때 "폴더별 편수" 묶음 머리글에 개수가 뜨는지와 "최근 24시간" 표가 비어 있지 않은지를 한 번 확인해 주시면 좋겠습니다.
