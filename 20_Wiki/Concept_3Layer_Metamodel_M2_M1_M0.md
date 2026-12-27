---
title: "개념 — 3층 메타모델 (M2 · M1 · M0)"
updated: "2026-12-25"
tags: [concept, metamodel, ontology, architecture]
---

# 3층 메타모델 (M2 · M1 · M0)

개인 AI 메모리와 사내 HR/노동법 컴플라이언스 시스템을 관통하는 공통 설계 문법입니다.

| 층위 | 정의 | 개인 메모리(CSP_memory) 적용 | 노동법 · 컴플라이언스 적용 |
|---|---|---|---|
| **M2 (원칙/규범)** | 시스템을 기술하는 메타 규칙·상위 규범 | `10_Core/` (profile, preferences, 프로토콜) | 노동관계법령 원문, 사내 기본 규정 (프롬프트 캐싱 고정층) |
| **M1 (기준/모델)** | 규범을 해석·적용하는 도메인 모델 | `20_Wiki/` (주제별 MOC·결정 이력) | 도급법·노조법 판례 기준, [[MOC_Labor_Law_Precedents]] |
| **M0 (사건/로그)** | 실제 발생하는 개별 사건·문서 | `30_Sources/` (개별 문서·대화 기록) | 개별 판례, 고용노동부 행정해석, 점검 대상 계약서 |

> **핵심 원칙:** 상위 규범(M2)과 실무 기준(M1)을 분리해 두면, 개별 사건(M0)이 새로 유입될 때마다 일관되게 해석·분류할 수 있습니다.

## 연결 노드
- [[Concept_CSP_Metamodel_4Layers]] · [[MOC_Labor_Law_Precedents]] · [[MOC_Personal_Strategy_Philosophy]]
