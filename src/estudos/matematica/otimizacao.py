"""Algoritmos de otimização."""

from collections.abc import Callable

import numpy as np


def gradiente_descendente(
    grad: Callable[[np.ndarray], np.ndarray],
    x0: np.ndarray,
    lr: float = 0.1,
    n_iter: int = 1000,
    tol: float = 1e-8,
) -> tuple[np.ndarray, list[np.ndarray]]:
    """Minimiza uma função a partir do seu gradiente.

    x_{t+1} = x_t - lr · ∇f(x_t)

    Retorna o ponto final e a trajetória (útil para plotar).
    """
    x = np.asarray(x0, dtype=float).copy()
    trajetoria = [x.copy()]
    for _ in range(n_iter):
        passo = lr * grad(x)
        x = x - passo
        trajetoria.append(x.copy())
        if np.linalg.norm(passo) < tol:
            break
    return x, trajetoria


# TODO: implementar momentum, RMSProp e Adam (trilhas/matematica/04-otimizacao)
