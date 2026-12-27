---
title: "Claude.ai에서 플랜, Claude Code에서 빌드하는 워크플로우 비용 최적화"
drive_id: "1hhCVkcqh8XrSVFAgrSKYIjIzvr708kWIM7EvlBpoj30"
drive_url: "https://docs.google.com/document/d/1hhCVkcqh8XrSVFAgrSKYIjIzvr708kWIM7EvlBpoj30/edit"
doc_type: "gdoc"
modified: "2026-10-29"
domain: "AI-Ecosystem"
tags:
  - source
  - cost-optimization
  - hybrid-routing
  - claude-code
---

# Claude.ai에서 플랜, Claude Code에서 빌드하는 워크플로우 비용 최적화

> **원본 링크:** [Google Drive에서 열기](https://docs.google.com/document/d/1hhCVkcqh8XrSVFAgrSKYIjIzvr708kWIM7EvlBpoj30/edit)

## 핵심 요약
Claude.ai 정액제 구독으로 아키텍처·스펙(SPEC.md, CLAUDE.md)을 확정한 뒤, 토큰 소모가 큰 Claude Code 빌드·반복 단계는 로컬(Ollama) 및 오픈웨이트 API로 라우팅해 비용을 50~80% 절감하는 3-Tier 하이브리드 아키텍처.

## 주요 인사이트 & 결정사항
- 설계(프론티어 정액제)와 실행/반복(로컬·저비용 오픈웨이트 모델)을 분리하는 3-Tier 라우팅
- SPEC.md와 CLAUDE.md로 설계 맥락을 압축해 넘기면 하위 모델에서도 높은 구현 품질 유지

## 연결된 위키 노드
[[MOC_AI_Ecosystem_Trends]] · [[Concept_Plan_Build_Hybrid_Routing]] · [[SRC_17_모델하네스_에이전트_추천]]
