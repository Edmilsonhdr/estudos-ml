import numpy as np
import pytest

from estudos.ml.regressao_linear import RegressaoLinear


@pytest.fixture
def dados_lineares():
    rng = np.random.default_rng(42)
    X = rng.normal(size=(200, 3))
    w_real, b_real = np.array([2.0, -1.0, 0.5]), 4.0
    y = X @ w_real + b_real + rng.normal(scale=0.01, size=200)
    return X, y, w_real, b_real


@pytest.mark.parametrize("metodo", ["normal", "gradiente"])
def test_regressao_linear_recupera_parametros(dados_lineares, metodo):
    X, y, w_real, b_real = dados_lineares
    modelo = RegressaoLinear(metodo=metodo).fit(X, y)
    np.testing.assert_allclose(modelo.w, w_real, atol=0.01)
    assert modelo.b == pytest.approx(b_real, abs=0.01)


def test_regressao_linear_igual_ao_sklearn(dados_lineares):
    from sklearn.linear_model import LinearRegression

    X, y, *_ = dados_lineares
    nosso = RegressaoLinear().fit(X, y).predict(X)
    sk = LinearRegression().fit(X, y).predict(X)
    np.testing.assert_allclose(nosso, sk, atol=1e-8)
