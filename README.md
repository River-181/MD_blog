<<<<<<< HEAD
# 기계학습과 딥러닝 노트 사이트 (Machine Learning and Deep Learning_CNU)

MkDocs + Material 테마로 구축한 "기계학습과 딥러닝" 강의 노트 아카이브입니다. 강의 요약, 모델 설명, 실습, Streamlit 데모를 한 곳에서 관리합니다.

## 빠른 시작

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve
```

로컬 서버가 `http://127.0.0.1:8000`에서 실행됩니다.

## 폴더 구조

```
.
├── docs/
│   ├── index.md               # 홈페이지
│   ├── about.md               # 소개 & 운영 가이드
│   ├── lectures/              # 강의 요약 섹션
│   ├── models/                # 모델 설명 아티클
│   ├── tutorials/             # 실습 자료
│   ├── streamlit-demo/        # Streamlit 앱 실행 안내
│   ├── templates/             # 문서 작성 템플릿
│   ├── assets/                # 이미지/다이어그램
│   ├── javascripts/           # MathJax 설정
│   └── stylesheets/           # CSS 스타일시트
├── overrides/                 # Material 테마 커스터마이징
│   ├── main.html              # 메인 템플릿 오버라이드
│   └── partials/              # 부분 템플릿 (댓글 등)
├── 강의 요약 파일들/           # 📚 강의 정리 마크다운
│   ├── 기계학습과 딥러닝_01_Summary_데이터분석기초.md
│   ├── 기계학습과 딥러닝_02_Summary_탐색적 데이터 분석(EDA).md
│   └── 기계학습과 딥러닝_03_summary_머신러닝 예측 모델.md
├── Jupyter 노트북들/          # 📓 실습용 노트북
│   ├── ML_DL_cnu_02.ipynb
│   ├── ML_DL_cnu_03.ipynb
│   ├── ML_DL_cnu_04-1.ipynb
│   └── ML_DL_cnu_04_2.ipynb
├── Streamlit 앱들/            # 🚀 데모 애플리케이션
│   ├── app_1.py
│   ├── app_2.py
│   └── app_3.py
├── mkdocs.yml                 # MkDocs 설정 파일
├── requirements.txt           # Python 패키지 의존성
└── README.md                  # 프로젝트 설명서
```

## 문서 작성 흐름

1. 템플릿(`docs/templates`)을 복사해 새 문서를 작성합니다.
2. `docs/<section>/` 경로로 저장하고, `mkdocs.yml`의 `nav`에 링크를 추가합니다.
3. 이미지 및 다이어그램은 `docs/assets/`에 배치합니다.
4. PR 또는 커밋 후 `mkdocs gh-deploy`로 배포합니다.

## Giscus 댓글 설정

1. 리포지토리 **Discussions** 활성화.
2. [giscus.app](https://giscus.app)에서 스크립트 생성.
3. `overrides/partials/comments.html`의 placeholder 값을 실제 값으로 교체.
4. 필요하면 `data-theme`를 `preferred_color_scheme`으로 두어 자동 라이트/다크 모드 전환을 유지합니다.

## 확장 아이디어

- `.github/workflows/gh-pages.yml`을 추가해 자동 배포 파이프라인 구성.
- `mkdocs-mermaid2-plugin`으로 수업 자료의 알고리즘 순서를 시각화.
- Streamlit 앱을 Streamlit Community Cloud에 업로드하고 링크를 Streamlit Demo 섹션에 추가.
=======
# Machine-Learning-and-Deep-Learning_CNU
머신러닝 딥러닝 강의 정리 노트
>>>>>>> ed06821993895d30dd81cdb5e51b80e1908744a8
