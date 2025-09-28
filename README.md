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
├── docs
│   ├── index.md               # 홈
│   ├── about.md               # 소개 & 운영 가이드
│   ├── models/                # 모델 설명 아티클
│   ├── lectures/              # 수업 요약
│   ├── tutorials/             # 실습 자료
│   ├── streamlit-demo/        # Streamlit 앱 실행 안내
│   ├── templates/             # 문서 템플릿 모음
│   ├── assets/                # 이미지/다이어그램 자산
│   └── javascripts/           # MathJax 설정
├── overrides/                 # Material 테마 오버라이드 (댓글 포함)
├── mkdocs.yml                 # 사이트 설정
├── requirements.txt           # Python 의존성
└── README.md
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
