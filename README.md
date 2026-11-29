# Estudos: Matemática, ML e Deep Learning

Repositório pessoal para aprender **entendendo por dentro**: cada conceito passa por três etapas.

1. **Teoria**: anotações em `trilhas/<área>/<tópico>/README.md`
2. **Implementação do zero**: código em `src/estudos/`, só com NumPy e coberto por testes em `tests/`
3. **Prática**: notebooks de exploração e, no fim de cada bloco, um projeto em `projetos/`

## Estrutura

```
trilhas/
  matematica/      álgebra linear, cálculo, probabilidade, otimização
  ml/              regressão, classificação, árvores, clustering, avaliação
  deep-learning/   MLP, backprop, PyTorch, CNNs, RNNs, Transformers
src/estudos/       implementações do zero (importáveis nos notebooks)
tests/             testes que provam que suas implementações estão corretas
projetos/          projetos práticos (copie _template com `make projeto`)
notas/             diário de estudos (uma nota por dia com `make nota`)
recursos/          livros, cursos e referências
dados/             datasets locais (ignorados pelo git)
```

## Começando

```bash
make setup        # cria .venv e instala tudo (base + jupyter + pytest)
make test         # roda os testes
make lab          # abre o JupyterLab (kernel "Python (estudos)")
make torch        # quando chegar na trilha de Deep Learning
```

Nos notebooks, importe suas próprias implementações:

```python
from estudos.ml.regressao_linear import RegressaoLinear
```

## Fluxo de estudo sugerido

1. `make nota` para abrir a nota do dia
2. Leia o README do tópico e estude pelos recursos indicados
3. Implemente em `src/estudos/...` e escreva o teste em `tests/`
4. Compare com a versão do scikit-learn / PyTorch num notebook
5. Marque o checklist em [ROADMAP.md](ROADMAP.md) e faça commit

O progresso geral fica em [ROADMAP.md](ROADMAP.md).
