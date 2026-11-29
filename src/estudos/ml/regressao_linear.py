"""Regressão linear do zero, com a mesma interface fit/predict do scikit-learn."""

from typing import Literal

import numpy as np


class RegressaoLinear:
    """y ≈ X·w + b

    metodo="normal":    solução fechada por mínimos quadrados
    metodo="gradiente": gradiente descendente sobre a MSE
    """

    def __init__(
        self,
        metodo: Literal["normal", "gradiente"] = "normal",
        lr: float = 0.01,
        n_iter: int = 5000,
    ):
        self.metodo = metodo
        self.lr = lr
        self.n_iter = n_iter
        self.w: np.ndarray | None = None
        self.b: float = 0.0
        self.historico_perda: list[float] = []

    def fit(self, X: np.ndarray, y: np.ndarray) -> "RegressaoLinear":
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)
        if self.metodo == "normal":
            self._fit_normal(X, y)
        else:
            self._fit_gradiente(X, y)
        return self

    def _fit_normal(self, X: np.ndarray, y: np.ndarray) -> None:
        # Adiciona coluna de 1s para o viés e resolve min ||Xb·θ - y||²
        Xb = np.c_[np.ones(len(X)), X]
        theta, *_ = np.linalg.lstsq(Xb, y, rcond=None)
        self.b, self.w = theta[0], theta[1:]

    def _fit_gradiente(self, X: np.ndarray, y: np.ndarray) -> None:
        n, d = X.shape
        self.w, self.b = np.zeros(d), 0.0
        for _ in range(self.n_iter):
            erro = X @ self.w + self.b - y
            self.historico_perda.append(float(np.mean(erro**2)))
            # ∂MSE/∂w = (2/n)·Xᵀ·erro   e   ∂MSE/∂b = (2/n)·Σ erro
            self.w -= self.lr * (2 / n) * X.T @ erro
            self.b -= self.lr * (2 / n) * erro.sum()

    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.w is None:
            raise RuntimeError("Chame fit() antes de predict().")
        return np.asarray(X, dtype=float) @ self.w + self.b
