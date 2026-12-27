---
title: "AIHR 설계 프레임워크: TOM과 SDM의 재정의"
source_repo: "github.com/foolpoet44/1st_brain"
source_path: "wiki/concepts/aihr-design-framework-tom-sdm.md"
tags: [hr-ax, tom, sdm, framework]
---

# AIHR 설계 프레임워크: TOM과 SDM의 재정의

HR AX를 설계할 때 도구를 먼저 고르지 않고, **Target Operating Model(TOM)**과 **Service Delivery Model(SDM)** 두 축으로 운영 구조를 재정의합니다.

## 1. Target Operating Model (TOM — 내부 작동 방식)
- **에이전트 기반 워크플로우**: 단순 프로세스 나열이 아니라 AI 에이전트와 서브 에이전트의 역할 분담 설계.
- **3가지 설계 질문**: ① AI가 어떤 데이터를 읽는가 ② 어느 지점에서 판단을 지원하는가 ③ 어느 시점에 사람에게 넘기는가([[Concept_Ledger_First_Human_Approval]]).

## 2. Service Delivery Model (SDM — 임직원 전달 경험)
- **Tier 1 (AI Self-Service)**: 단순 문의·반복 처리 자동 응대
- **Tier 2 (AI-Assisted HRBP)**: 복합 케이스에 대한 AI 초안 + HR 전문가 검토
- **Tier 3 (Human Judgment)**: 고위험 노무·조직·리더십 의사결정

## 연결 노드
- [[MOC_HR_AX_Agent_System]] · [[SRC_05_PRI_HR_AX_운영_아키텍처_제안]]
