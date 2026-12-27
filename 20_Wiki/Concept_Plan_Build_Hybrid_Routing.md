---
title: "개념 — Plan·Build 분리 & 비용 심리학 기반 하이브리드 라우팅"
updated: "2026-12-25"
tags: [concept, hybrid-routing, cost-optimization, model-harness]
---

# Plan · Build 분리 & 비용 심리학 기반 하이브리드 라우팅

단일 프론티어 모델에 모든 토큰을 태우지 않고, **설계(Plan)와 실행(Build)을 분리**해 비용을 50~80% 절감하면서 품질을 유지하는 실전 원칙입니다.

1. **Plan (고신뢰·정액제/프론티어)**: 아키텍처·스펙(`SPEC.md`, `CLAUDE.md`) 확정 및 최종 검증.
2. **Build (로컬 Ollama·오픈웨이트 API)**: 스펙이 명확한 구현·반복 테스트·대량 탐색은 실패 비용이 낮은 모델에 위임([[SRC_19_AI_코딩모델_성능_가격_분석]]).
3. **Model Harness 독립성**: OpenCode·Aider 등 모델 교체 가능한 하네스를 활용해 벤더 종속성 제거([[SRC_17_모델하네스_에이전트_추천]], [[SRC_18_Claude_플랜_코드_비용최적화]]).

## 연결 노드
- [[MOC_AI_Ecosystem_Trends]] · [[AI_Agent_Strategy_Meta_Harness]]
