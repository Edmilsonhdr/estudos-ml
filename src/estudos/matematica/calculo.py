"""Ferramentas de cálculo numérico."""

from collections.abc import Callable

import numpy as np


def gradiente_numerico(
    f: Callable[[np.ndarray], float], x: np.ndarray, h: float = 1e-5
) -> np.ndarray:
    """Aproxima o gradiente de f em x por diferenças centrais.

    df/dx_i ≈ (f(x + h·e_i) - f(x - h·e_i)) / 2h

    Use para conferir gradientes calculados à mão (gradient checking).
    """
    x = np.asarray(x, dtype=float)
    grad = np.zeros_like(x)
    for i in np.ndindex(x.shape):
        original = x[i]
        x[i] = original + h
        f_mais = f(x)
        x[i] = original - h
        f_menos = f(x)
        x[i] = original
        grad[i] = (f_mais - f_menos) / (2 * h)
    return grad
