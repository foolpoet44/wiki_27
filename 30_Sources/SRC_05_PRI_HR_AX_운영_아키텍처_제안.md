---
title: "PRI HR AX 운영 아키텍처 제안 — 외부 인프라 활용 중심 v0.1"
drive_id: "1HqCN0t2ctU-JPifOuvXzdy0VBf51yZqKy3W97SntAoA"
drive_url: "https://docs.google.com/document/d/1HqCN0t2ctU-JPifOuvXzdy0VBf51yZqKy3W97SntAoA/edit"
doc_type: "gdoc"
modified: "2026-11-07"
domain: "HR-AX"
tags:
  - source
  - architecture
  - hr-ax
  - control-plane
  - build-vs-buy
---

# PRI HR AX 운영 아키텍처 제안 — 외부 인프라 활용 중심 v0.1

> **원본 링크:** [Google Drive에서 열기](https://docs.google.com/document/d/1HqCN0t2ctU-JPifOuvXzdy0VBf51yZqKy3W97SntAoA/edit)

## 핵심 요약
Context·Workflow·Agent 3층 구조 위에 제어층(Control Plane)과 경험층(Portal·리더 콕핏)을 얹는 PRI HR AX 전체 아키텍처. 직접 구축(Build)은 업무 원장·스킬 온톨로지 등 HR 고유 자산 4가지로 한정하고 나머지는 외부 인프라를 활용.

## 주요 인사이트 & 결정사항
- 관리 대상은 도구가 아니라 '과제의 흐름(개인 → 팀 → 생산기술원)'
- Build vs Buy 명확화: HR 고유 자산 4종만 직접 개발, 실행 인프라는 외부 도구 활용

## 연결된 위키 노드
[[MOC_HR_AX_Agent_System]] · [[Concept_Ledger_First_Human_Approval]] · [[SRC_06_HR_멀티_에이전트_구현_플랜]]
