---
title: "데이터 정비 원칙 — 원문·추출·확정 분리"
source_repo: "github.com/foolpoet44/1st_brain"
source_path: "wiki/concepts/work-network-data-governance.md"
tags: [wiki-ops, data-governance, provenance]
---

# 원문 · 추출 · 확정 분리 원칙

지식·데이터를 AI로 처리할 때 원본이 오염되지 않도록 3단계를 엄격히 분리하는 원칙입니다.

1. **원문 (Raw Source)**: 절대 수정·덮어쓰기하지 않음 (`Google Drive 원본`).
2. **추출 (Extracted/Seed)**: AI가 초안으로 뽑아낸 요약·후보 (`00_Inbox/` 또는 `30_Sources/` 초안).
3. **확정 (Compiled Truth)**: 사람이 검토·승인해 정본으로 올린 지식 (`20_Wiki/`).

## 연결 노드
- [[MOC_Personal_Strategy_Philosophy]] · [[Wiki_1st_Brain_Lessons_202612]]
