import numpy as np

from estudos.matematica.calculo import gradiente_numerico
from estudos.matematica.otimizacao import gradiente_descendente


def test_gradiente_numerico_bate_com_analitico():
    # f(x) = x0² + 3·x0·x1  →  ∇f = (2·x0 + 3·x1, 3·x0)
    def f(x):
        return x[0] ** 2 + 3 * x[0] * x[1]

    x = np.array([1.0, 2.0])
    np.testing.assert_allclose(gradiente_numerico(f, x), [8.0, 3.0], atol=1e-6)


def test_gradiente_descendente_acha_minimo_de_quadratica():
    # f(x) = (x0 - 3)² + (x1 + 1)²  tem mínimo em (3, -1)
    def grad(x):
        return 2 * (x - np.array([3.0, -1.0]))

    x_min, trajetoria = gradiente_descendente(grad, x0=np.zeros(2), lr=0.1)
    np.testing.assert_allclose(x_min, [3.0, -1.0], atol=1e-4)
    assert len(trajetoria) > 1
