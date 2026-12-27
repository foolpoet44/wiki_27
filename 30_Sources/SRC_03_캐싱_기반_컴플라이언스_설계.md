---
title: "캐싱 기반 컴플라이언스 설계 (2026-12-17)"
drive_id: "1F688AzGs8iW_ySCY5lzm53ErWI2azKqmDtJ5F4t1h4Q"
drive_url: "https://docs.google.com/document/d/1F688AzGs8iW_ySCY5lzm53ErWI2azKqmDtJ5F4t1h4Q/edit"
doc_type: "gdoc"
modified: "2026-12-17"
domain: "HR-AX"
tags:
  - source
  - compliance
  - prompt-caching
  - local-llm
---

# 캐싱 기반 컴플라이언스 설계 (2026-12-17)

> **원본 링크:** [Google Drive에서 열기](https://docs.google.com/document/d/1F688AzGs8iW_ySCY5lzm53ErWI2azKqmDtJ5F4t1h4Q/edit)

## 핵심 요약
사내 로컬 모델 환경에서 규정 문서는 프롬프트 캐싱(4층 구조)으로 고정해 두고, 점검 대상 문서만 교체하며 컴플라이언스를 검토하고 법령 해석 케이스를 축적하는 설계안.

## 주요 인사이트 & 결정사항
- 사내 보안 제약(로컬 LLM) 하에서 긴 사규·법령 컨텍스트를 효율화하는 프롬프트 캐싱 4층 구조
- 단발성 점검이 아닌 법령 적용 해석 케이스 수집 기능 결합

## 연결된 위키 노드
[[MOC_HR_AX_Agent_System]] · [[SRC_02_HANDOFF_labor_radar_layer2]]
