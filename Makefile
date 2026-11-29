.PHONY: setup torch test lint fmt lab nota projeto

VENV := .venv
PY := $(VENV)/bin/python
DATA := $(shell date +%Y-%m-%d)

# Usa o uv se estiver instalado (mais rápido e não precisa de python3-venv)
UV := $(shell command -v uv 2>/dev/null || ls $(HOME)/.local/bin/uv 2>/dev/null)
ifeq ($(UV),)
  MKVENV := python3 -m venv $(VENV) && $(PY) -m pip install -U pip
  PIP := $(PY) -m pip install
else
  MKVENV := $(UV) venv $(VENV)
  PIP := $(UV) pip install --python $(PY)
endif

setup:            ## Cria o venv e instala dependências base + dev
	test -d $(VENV) || ($(MKVENV))
	$(PIP) -e ".[dev]"
	$(PY) -m ipykernel install --user --name estudos --display-name "Python (estudos)"

torch:            ## Opcional: PyTorch (CPU) local. Para treinar, prefira o Colab com GPU
	@echo "Aviso: o PyTorch ocupa ~1 GB. Se for treinar no Colab, não precisa instalar localmente."
	$(PIP) torch torchvision --index-url https://download.pytorch.org/whl/cpu

test:             ## Roda os testes das implementações do zero
	$(PY) -m pytest

lint:
	$(VENV)/bin/ruff check src tests

fmt:
	$(VENV)/bin/ruff format src tests

lab:              ## Abre o JupyterLab
	$(VENV)/bin/jupyter lab

nota:             ## Cria a nota do dia em notas/ (diário de estudos)
	@test -f notas/$(DATA).md || sed "s/{{DATA}}/$(DATA)/" notas/_template.md > notas/$(DATA).md
	@echo "notas/$(DATA).md"

projeto:          ## Cria um projeto novo: make projeto NOME=classificador-mnist
	@test -n "$(NOME)" || (echo "Use: make projeto NOME=nome-do-projeto" && exit 1)
	cp -r projetos/_template projetos/$(NOME)
	@echo "Criado projetos/$(NOME)"
