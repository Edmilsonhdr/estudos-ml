"""Detecta onde o código está rodando (Colab ou máquina local) e onde guardar arquivos.

No Colab, tudo em /content é apagado quando a sessão reinicia. Por isso, datasets e
modelos treinados vão para o Google Drive quando ele estiver montado.
"""

import sys
from pathlib import Path

RAIZ_REPO = Path(__file__).resolve().parents[2]
DRIVE = Path("/content/drive/MyDrive/estudos-ml")


def no_colab() -> bool:
    return "google.colab" in sys.modules


def drive_montado() -> bool:
    return Path("/content/drive/MyDrive").is_dir()


def montar_drive() -> None:
    """Monta o Google Drive (pede autorização na primeira vez). Só funciona no Colab."""
    if not no_colab():
        print("Não está no Colab: usando as pastas locais.")
        return
    from google.colab import drive  # type: ignore[import-not-found]

    drive.mount("/content/drive")


def pasta_dados() -> Path:
    """Pasta de datasets: Drive no Colab (se montado) ou dados/ no repositório."""
    pasta = DRIVE / "dados" if no_colab() and drive_montado() else RAIZ_REPO / "dados"
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta


def pasta_modelos() -> Path:
    """Pasta para salvar modelos treinados (checkpoints do PyTorch, etc.)."""
    pasta = DRIVE / "modelos" if no_colab() and drive_montado() else RAIZ_REPO / "modelos"
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta


def dispositivo() -> str:
    """'cuda' se houver GPU disponível para o PyTorch, senão 'cpu'."""
    try:
        import torch
    except ImportError:
        return "cpu"
    return "cuda" if torch.cuda.is_available() else "cpu"
