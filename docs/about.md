---
title: About
icon: material/information
---

# About

**기계학습과 딥러닝** 강의 내용을 체계적으로 정리하고 공유하기 위한 사이트입니다. 이 자료는 강의 수강생과 스터디 멤버가 함께 학습하고 토론하는 데 도움을 주기 위해 제작되었습니다.

## 작성 원칙

- 정확한 개념 전달을 위해 공식 문헌과 강의 자료를 참고합니다.
- 모든 코드 예시는 재현 가능한 형태로 제공합니다.
- 실험 결과는 사용한 환경, 데이터, 파라미터를 명시합니다.

## 사이트 운영 Tip

### 댓글 시스템(Giscus) 설정

1. GitHub 리포지토리에서 **Discussions**를 활성화합니다.
2. [Giscus](https://giscus.app/)에서 다음 정보를 입력합니다.
   - GitHub 리포지토리
   - Discussion 카테고리 (예: `General`)
   - 다국어 지원을 위해 `Language`를 `한국어` 또는 `auto`로 설정
3. 스크립트 생성 후 `overrides/partials/comments.html`에 발급된 값을 채워 넣습니다.
4. `mkdocs.yml`에 설정된 `repo_url`, `repo_name`을 자신의 리포지토리로 수정합니다.

### 배포

- `mkdocs gh-deploy` 명령으로 GitHub Pages에 바로 배포할 수 있습니다.
- 또는 `/.github/workflows/deploy.yml` GitHub Actions를 추가해 push 시 자동 배포하도록 구성하세요.

### 협업

- 문서 추가 시 `docs/templates`에 있는 템플릿을 복사해 메타데이터를 채워 넣습니다.
- 큰 변경 사항은 Pull Request로 공유하고 리뷰를 요청합니다.

## 문의

질문이나 제안은 GitHub Discussions 또는 Issues로 남겨주세요. 학습 관련 질문은 최대한 빠르게 답변하겠습니다.
