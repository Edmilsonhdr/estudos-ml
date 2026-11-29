.PHONY: setup torch test lint fmt lab nota projeto

VENV := .venv
PY := $(VENV)/bin/python
DATA := $(shell date +%Y-%m-%d)

setup:            ## Cria o venv e instala dependências base + dev
	python3 -m venv $(VENV)
	$(PY) -m pip install -U pip
	$(PY) -m pip install -e ".[dev]"
	$(PY) -m ipykernel install --user --name estudos --display-name "Python (estudos)"

torch:            ## Instala PyTorch (CPU) para a trilha de Deep Learning
	$(PY) -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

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
