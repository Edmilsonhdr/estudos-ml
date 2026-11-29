from estudos import ambiente


def test_fora_do_colab_usa_pastas_do_repositorio():
    assert not ambiente.no_colab()
    assert ambiente.pasta_dados() == ambiente.RAIZ_REPO / "dados"


def test_dispositivo_sem_gpu_ou_sem_torch_e_cpu():
    assert ambiente.dispositivo() in {"cpu", "cuda"}
