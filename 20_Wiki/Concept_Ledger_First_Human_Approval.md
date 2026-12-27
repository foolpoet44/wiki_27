---
title: "개념 — 장부 우선 · 사람 승인 · 실행 분리"
updated: "2026-12-25"
tags: [concept, hr-ax, multi-agent, human-in-the-loop]
---

# 장부 우선 · 사람 승인 · 실행 분리 원칙

HR 및 조직 운영 에이전트를 설계할 때 반복적으로 적용되는 3대 안전·신뢰 원칙입니다.

1. **장부 우선 (Ledger-First)**: 모든 상태 전이와 작업 요청을 먼저 원장/DB에 기록해 추적 가능성을 확보한다.
2. **사람 승인 (Human-in-the-Loop)**: AI의 판단과 제안이 실제 인사·운영 결정으로 이어지기 전, 반드시 사람(리더/담당자)의 승인 게이트를 거친다.
3. **실행 분리**: 조정자(상태 전이표)와 실제 외부 실행기(API/메일/시스템 연동)를 분리해 오작동 반경을 최소화한다.

## 적용 문서
- [[SRC_05_PRI_HR_AX_운영_아키텍처_제안]]
- [[SRC_06_HR_멀티_에이전트_구현_플랜]]
- [[SRC_08_Orkes_사용_가이드]]
- [[Concept_CSP_Metamodel_4Layers]] · [[Concept_System_Health_Flow_And_Translation]]
