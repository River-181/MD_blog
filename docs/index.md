---
title: 홈
icon: material/home
---

# 기계학습과 딥러닝 노트

> "배운 내용을 정리하면 이해가 더 깊어진다." 이 사이트는 **기계학습과 딥러닝** 강의를 따라가며 핵심 개념과 실습을 체계적으로 기록하기 위한 공간입니다.

## 바로가기

- [모델 설명](models/index.md): 알고리즘과 모델 구조를 시각 자료와 함께 정리합니다.
- [수업 요약](lectures/index.md): 강의 별 학습 목표, 핵심 개념, 수식을 요약합니다.
- [실습](tutorials/index.md): 코드와 실습 가이드를 단계별로 설명합니다.
- [Streamlit Demo](streamlit-demo/index.md): `app.py` 기반 데모 실행 방법을 안내합니다.

## 콘텐츠 구조

```mermaid
graph TD
    root((프로젝트 루트))
    root --> docs[docs/]
    root --> notebooks[notebooks/]
    root --> streamlit[streamlit-apps/]
    root --> lectures_dir[lectures/]

    docs --> docs_index[index.md]
    docs --> models_dir[models/]
    docs --> lectures_docs[lectures/]
    docs --> tutorials_dir[tutorials/]
    docs --> streamlit_doc[streamlit-demo/]
    docs --> templates_dir[templates/]
    docs --> assets_dir[assets/]

    models_dir --> linear_reg[models/linear-regression.md]
    lectures_docs --> intro_lecture[lectures/2024-03-04-intro.md]
    lectures_docs --> summary1["lectures/기계학습과 딥러닝_01_Summary_데이터분석기초.md"]
    lectures_docs --> summary2["lectures/기계학습과 딥러닝_02_Summary_탐색적 데이터 분석(EDA).md"]
    lectures_docs --> summary3["lectures/기계학습과 딥러닝_03_summary_머신러닝 예측 모델.md"]
    tutorials_dir --> gd_tutorial[tutorials/linear-regression-gradient-descent.md]
    streamlit_doc --> streamlit_index[streamlit-demo/index.md]

    notebooks --> nb02[ML_DL_cnu_02.ipynb]
    notebooks --> nb03[ML_DL_cnu_03.ipynb]
    notebooks --> nb04a[ML_DL_cnu_04-1.ipynb]
    notebooks --> nb04b[ML_DL_cnu_04_2.ipynb]

    streamlit --> app1[app_1.py]
    streamlit --> app2[app_2.py]
    streamlit --> app3[app_3.py]
```

!!! info "폴더별 역할"
    - `docs/`: MkDocs가 빌드하는 모든 웹 페이지와 자산을 저장합니다.
    - `notebooks/`: 강의 실습에 사용한 Jupyter 노트북 아카이브.
    - `streamlit-apps/`: 강의에서 활용할 Streamlit 데모 코드.
    - `lectures/`: 추가 강의 자료(원본 PDF, 참고 파일 등)를 보관하는 공간으로 예약해두었습니다.

## 최신 업데이트

!!! note "업데이트 로그"
    - 2024-03-05: 첫 모델 아티클 **선형 회귀**, 1주차 강의 요약, 경사하강법 실습 가이드 추가.

## 사이트 활용 가이드

1. **강의 후 복습**: 수업 요약에서 핵심 포인트를 정리하고, 모델 설명으로 개념을 확장하세요.
2. **실습 연계**: 실습 섹션의 코드 블록을 따라 하며 지식을 실제 모델로 연결합니다.
3. **실험 공유**: Streamlit 데모를 실행해보고 피드백은 댓글 또는 GitHub Discussions로 남겨주세요.

## 커뮤니티 피드백

댓글 시스템은 Giscus 기반으로 동작합니다. GitHub 계정으로 로그인 한 후 의견을 남길 수 있습니다. 설정 방법은 [운영 가이드](about.md#사이트-운영-tip)를 참고하세요.
