---
title: 모델명
summary: 간단한 한줄 요약
categories:
  - 모델 설명
tags:
  - TODO
icon: material/lightbulb-on-outline
date: 2024-01-01
status: draft
---

# {{ 페이지 제목 예: 선형 회귀 }}

## 1. 개요
- 문제 정의
- 아이디어 한줄 정리

## 2. 직관과 사례
- 간단한 예시 또는 데이터셋 소개

## 3. 아키텍처
```mermaid
flowchart TD
    X[입력 특성] -->|가중치| Y[출력]
```

## 4. 수식 정리
$$
\mathcal{L}(w) = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2
$$

!!! tip "수식 작성"
    MathJax를 사용하므로 인라인은 `$...$`, 블록은 `$$...$$`로 감싸세요.

## 5. 학습 절차
1. 데이터 전처리
2. 학습/검증 분리
3. 최적화 알고리즘
4. 수렴 조건

## 6. 구현
=== "PyTorch"
    ```python
    import torch
    # TODO: 코드 예시
    ```
=== "TensorFlow"
    ```python
    import tensorflow as tf
    # TODO: 코드 예시
    ```

## 7. 하이퍼파라미터 & 실험 노트
- 학습률, 배치 크기 등 기록

## 8. 참고 자료
- [원 논문](https://)
- [추가 자료](https://)
