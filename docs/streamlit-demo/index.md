---
title: Streamlit Demo
icon: material/web
---

# Streamlit 데모 실행 가이드

강의에서 다룬 모델을 바로 체험할 수 있도록 간단한 Streamlit 앱(`app.py`)을 제공하고 있습니다. 아래 안내에 따라 로컬에서 실행해보세요.

## 1. 환경 준비

```bash
# 리포지토리 클론
git clone https://github.com/<your-github-username>/<your-repo-name>.git
cd <your-repo-name>

# 가상환경 생성 (선택 사항이지만 권장)
python -m venv .venv
source .venv/bin/activate  # Windows는 .venv\\Scripts\\activate

# 필수 패키지 설치
pip install -r requirements.txt
```

## 2. Streamlit 실행

```bash
streamlit run app.py
```

앱이 실행되면 기본 브라우저가 열리고 `http://localhost:8501`에서 데모를 확인할 수 있습니다.

!!! info "앱 파일 위치"
    - `app.py`를 리포지토리 루트에 두고, 데이터나 모델 가중치 파일은 `streamlit_demo/` 폴더로 정리하는 것을 권장합니다.

## 3. UI 소개

- **입력 패널**: 사용자가 실험할 수 있는 하이퍼파라미터 입력.
- **결과 패널**: 예측 결과, 손실 그래프, 샘플 출력.
- **해설 카드**: 모델의 동작과 한계 설명.

## 4. 배포 아이디어

- Streamlit Community Cloud에 업로드하면 무료로 공유할 수 있습니다.
- GitHub Actions로 모델을 주기적으로 학습하고 결과를 앱에 반영할 수도 있습니다.

## 5. 문제 해결

| 상황 | 해결 방법 |
| --- | --- |
| `ModuleNotFoundError` | `pip install -r requirements.txt`로 의존성 확인 |
| 포트 충돌 | `streamlit run app.py --server.port 8502`처럼 포트 변경 |
| 브라우저가 열리지 않음 | URL을 직접 입력하거나 방화벽 설정 확인 |

!!! tip "노트와 연계"
    실습 노트와 Streamlit 앱의 파라미터 설명을 연결하면 사용자가 이해하기 쉽습니다.
