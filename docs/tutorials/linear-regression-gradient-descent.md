---
title: 경사하강법으로 선형 회귀 구현하기
summary: NumPy만으로 경사하강법 기반 선형 회귀를 구현하고 시각화하는 실습
categories:
  - 실습
tags:
  - 선형회귀
  - 경사하강법
date: 2024-03-05
icon: material/laptop
status: published
---

# 경사하강법으로 선형 회귀 구현하기

## Prerequisites
- Python 3.10+
- `numpy`, `matplotlib`, `scikit-learn`
- 주피터 노트북 혹은 Colab 환경

## Dataset
- `sklearn.datasets`의 `make_regression`으로 합성 데이터 생성
- 특성 수 1, 노이즈 15로 설정하여 시각적으로 이해하기 쉽게 구성

## Step-by-Step

=== "1. 데이터 준비"
    ```python
    from sklearn.datasets import make_regression
    import numpy as np

    X, y = make_regression(n_samples=200, n_features=1, noise=15, random_state=42)
    X = np.hstack([np.ones((X.shape[0], 1)), X])  # 편향 항 추가
    y = y.reshape(-1, 1)
    ```

=== "2. 파라미터 초기화"
    ```python
    theta = np.zeros((2, 1))  # [bias, weight]
    lr = 0.01
    epochs = 500
    history = []
    ```

=== "3. 경사하강법 학습"
    ```python
    for epoch in range(epochs):
        preds = X @ theta
        error = preds - y
        grad = (X.T @ error) / len(X)
        theta -= lr * grad
        loss = (error ** 2).mean()
        history.append(loss)

    print(f"bias={theta[0,0]:.3f}, weight={theta[1,0]:.3f}")
    ```

=== "4. 학습 곡선 시각화"
    ```python
    import matplotlib.pyplot as plt

    plt.plot(history)
    plt.xlabel("Epoch")
    plt.ylabel("MSE")
    plt.title("Gradient Descent Convergence")
    plt.show()
    ```

=== "5. 예측 결과 시각화"
    ```python
    plt.scatter(X[:, 1], y, label="Ground Truth")
    plt.plot(X[:, 1], X @ theta, color="red", label="Prediction")
    plt.legend()
    plt.show()
    ```

## 결과 해석
- 몇백 회 학습 후 MSE가 안정적으로 감소하며 수렴합니다.
- 학습된 파라미터는 scikit-learn의 `LinearRegression` 결과와 거의 일치.
- 노이즈가 큰 경우 학습률 조정이나 반복 횟수 증가가 필요할 수 있습니다.

## 확장 아이디어
- 미니배치/확률적 경사하강법(SGD)으로 변경.
- 다중 특성 데이터에 정규화 기법 적용.
- Ridge/Lasso 정규화 추가하여 과적합 비교.

## 참고 자료
- [sklearn.linear_model.LinearRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html)
- [경사하강법 설명](https://developers.google.com/machine-learning/crash-course/reducing-loss/gradient-descent?hl=ko)
