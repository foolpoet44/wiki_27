---
title: "HR 멀티 에이전트 구현 플랜 & 실행 가이드"
drive_id: "1HruHbofyEIQvXHByArsK5gFrMBxd6xLN1yD_i8s24ik"
drive_url: "https://docs.google.com/document/d/1HruHbofyEIQvXHByArsK5gFrMBxd6xLN1yD_i8s24ik/edit"
doc_type: "gdoc"
modified: "2026-10-26"
domain: "HR-AX"
tags:
  - source
  - multi-agent
  - architecture
  - mariadb
  - mvp
---

# HR 멀티 에이전트 구현 플랜 & 실행 가이드

> **원본 링크:** [Google Drive에서 열기](https://docs.google.com/document/d/1HruHbofyEIQvXHByArsK5gFrMBxd6xLN1yD_i8s24ik/edit)

## 핵심 요약
'장부 우선 · 사람 승인 · 실행 분리' 원칙을 유지하면서 1차 구현을 React·FastAPI·MariaDB·LLM 어댑터 4개 구성요소로 슬림화하여 '가상 채용요청 1건 완주'를 시연하는 실행 가이드.

## 주요 인사이트 & 결정사항
- 과잉 엔지니어링 배제: Redis/Celery 대신 MariaDB 작업 테이블 큐(FOR UPDATE SKIP LOCKED) 활용
- 장부 우선(Ledger-First) + 사람 승인(Human-in-the-Loop) + 실행 분리

## 연결된 위키 노드
[[MOC_HR_AX_Agent_System]] · [[Concept_Ledger_First_Human_Approval]] · [[SRC_08_Orkes_사용_가이드]]
