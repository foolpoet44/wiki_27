---
title: "MOC — HR AX & 멀티 에이전트 시스템"
updated: "2026-12-25"
tags: [moc, hr-ax, multi-agent, workflow, compliance]
---

# HR AX & 멀티 에이전트 지식 지도

## 1. 전체 아키텍처 & 설계 프레임워크
- [[SRC_05_PRI_HR_AX_운영_아키텍처_제안]] : Context·Workflow·Agent 3층 + Control Plane + Portal. Build는 고유 자산 4종으로 한정.
- [[HR_AX_TOM_SDM_Framework]] *(1st_brain)* : Target Operating Model(TOM)과 Service Delivery Model(SDM) 2축 설계.
- [[HR_AX_Case_Analysis_3Connections]] *(1st_brain)* : 업무·판단·조직 세 연결 원리 기반 HR AX 사례 분석 틀 (원본: [[SRC_28_26년_본부별_HR_AX사례_분석_월례회]]).
- [[SRC_21_EX_OI_통합_전략_로드맵]] : EX Intelligence(미시 신호) × Organizational Intelligence(거시 사고) 폐쇄 루프 전략.
- [[SRC_31_Workflow_AX_Dashboard]] : 개인 업무 Activity 분해 및 AX 가능성 롤업 대시보드.
- [[SRC_30_LG_HR_Conference_HRBP_AX]] : AX 업무효율화를 통한 HRBP 확대 운영체계.
- [[SRC_22_2026_AX_역량강화_업무계획]] · [[SRC_25_Physical_AI_산업인력_직무교육_설계]] : 현장 과제·Physical AI 대응 역량강화.
- [[SRC_20_패스트캠퍼스_HRDer_AI_Agent_설계가이드]] : Just Chat → HR AI 아키텍트 전환 4단계 엔진.
- [[SRC_07_Workday_Work_Intelligence_심층_분석]] : HR 기본 단위가 Job에서 **Task**로 이동.
- [[SRC_04_HR_버티컬_워크플로우_구성_사례]] · [[SRC_29_HR_Talent_Development_Vertical_Workflow]] : 도메인별 특화 워크플로우 + 육성 상세 설계.

## 2. 조직심리 · 신뢰 · 공정성 · 인간 중심 게이트
- [[HR_Conceptual_Atoms]] *(1st_brain)* : HR 핵심 지식 원자 허브.
- [[IO_Psych_AI_Psychological_Contract]] *(1st_brain)* : AI 도입은 기술 배치가 아니라 심리적 계약의 재협상.
- [[SRC_26_Paper_Building_Trust_in_HR_AI]] · [[SRC_27_Paper_Fairness_AI_Performance_Prediction]] : HR AI 신뢰 및 공정성 인식 연구 논문.
- [[IO_Psych_Decision_Fatigue]] *(1st_brain)* : 결정 피로를 줄이는 사전 필터·예외 에스컬레이션·일괄 결재 구조.

## 3. 구현 원칙 & 오케스트레이션
- [[Concept_Ledger_First_Human_Approval]] : 장부 우선 · 사람 승인 · 실행 분리 원칙.
- [[Concept_System_Health_Flow_And_Translation]] : 흐름 중심 시스템 건강(`미배정 0 · 경과 ≤3일 · 7일 내 결정 ≥1`), 결과 상태 번역, 소화 제어.
- [[SRC_06_HR_멀티_에이전트_구현_플랜]] : 4개 핵심 구성요소로 슬림화해 가상 채용요청 1건 완주 시연.
- [[SRC_08_Orkes_사용_가이드]] : Conductor 기반 Orkes로 HR 에이전트 1호 루프 구현.

## 4. 노동법 레이더 & 컴플라이언스
- → 상세 주제 지도: [[MOC_Labor_Law_Precedents]]
