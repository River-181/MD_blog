---
title: 선형 회귀 (Linear Regression)
summary: 연속형 목표 변수를 예측하는 가장 기본적인 지도 학습 모델
categories:
  - 모델 설명
tags:
  - 회귀
  - 지도학습
date: 2024-03-01
icon: material/chart-bell-curve
template: model
---

# 선형 회귀

## 1. 개요
- **문제 정의**: 입력 특성 $\mathbf{x} \in \mathbb{R}^d$와 연속형 타깃 $y \in \mathbb{R}$가 주어졌을 때, $\hat{y} = \mathbf{w}^\top \mathbf{x} + b$ 형태로 관계를 근사합니다.
- **핵심 아이디어**: 가중치 벡터 $\mathbf{w}$를 최적화하여 평균 제곱 오차를 최소화합니다.

## 2. 직관과 사례
- 학생의 공부 시간과 성적 간의 관계, 주택의 면적과 가격 등 선형적인 경향을 보이는 데이터를 설명하는 데 적합합니다.

## 3. 아키텍처
```mermaid
flowchart LR
    X[입력 특성 $x_1, x_2, \dots, x_d$] -->|가중치 $w_1, \dots, w_d$| SUM((가중합))
    B[편향 $b$] --> SUM
    SUM --> Y[예측 $\hat{y}$]
```

## 4. 수식 정리
- **모델**: $\hat{y}_i = \mathbf{w}^\top \mathbf{x}_i + b$
- **손실 함수 (MSE)**:
  $$
  \mathcal{L}(\mathbf{w}, b) = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2
  $$
- **정규화 (Ridge)**:
  $$
  \mathcal{L}_{\text{ridge}} = \mathcal{L} + \lambda \lVert \mathbf{w} \rVert_2^2
  $$

## 5. 학습 절차
1. 데이터 정규화 및 훈련/검증 분리.
2. 초기 가중치 설정 후 경사하강법(Gradient Descent) 반복.
3. 학습률 $\eta$를 조절하며 수렴 여부를 모니터링.
4. 검증 세트 MSE가 최소가 되는 시점의 파라미터 선택.

## 6. 구현
=== "PyTorch"
    ```python
    import torch
    from torch import nn

    class LinearRegression(nn.Module):
        def __init__(self, in_features: int):
            super().__init__()
            self.linear = nn.Linear(in_features, 1)

        def forward(self, x):
            return self.linear(x)

    model = LinearRegression(in_features=3)
    criterion = nn.MSELoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

    for x_batch, y_batch in dataloader:
        optimizer.zero_grad()
        preds = model(x_batch)
        loss = criterion(preds, y_batch)
        loss.backward()
        optimizer.step()
    ```
=== "TensorFlow"
    ```python
    import tensorflow as tf

    model = tf.keras.Sequential([
        tf.keras.layers.Dense(1, input_shape=(3,), activation=None)
    ])
    model.compile(optimizer=tf.keras.optimizers.SGD(learning_rate=0.01),
                  loss="mse")
    model.fit(x_train, y_train, epochs=200, batch_size=32,
              validation_data=(x_val, y_val))
    ```

## 7. 하이퍼파라미터 & 실험 노트
- 학습률 $\eta$: 너무 크면 발산, 너무 작으면 수렴이 느립니다.
- 정규화 계수 $\lambda$: 과적합(Overfitting) 방지.
- 반복 횟수(Epoch): 검증 손실이 증가하면 조기 종료를 고려하세요.

## 8. 참고 자료
- [An Introduction to Statistical Learning](https://www.statlearning.com/)
- [Deep Learning Specialization - Linear Regression 노트](https://www.coursera.org/learn/machine-learning/)
