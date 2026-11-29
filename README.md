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
make torch        # opcional: só se quiser rodar Deep Learning localmente (prefira o Colab)
```

Nos notebooks, importe suas próprias implementações:

```python
from estudos.ml.regressao_linear import RegressaoLinear
```

## Usando no Google Colab

A ideia é escrever o código na sua máquina (é leve) e rodar o que é pesado no Colab:

```
sua máquina: escreve src/ e roda make test  →  git push  →  Colab: notebooks e treinos com GPU
```

**Abrir um notebook:** use o botão [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Edmilsonhdr/estudos-ml/blob/main/trilhas/ml/01-regressao-linear/notebooks/01-do-zero-vs-sklearn.ipynb) nos READMEs, ou no Colab vá em *Arquivo → Abrir notebook → GitHub* e digite `Edmilsonhdr/estudos-ml`.

**Primeira célula:** todo notebook começa com uma célula de setup. No Colab ela clona (ou atualiza) este repositório e deixa `from estudos...` funcionando. Na sua máquina ela não faz nada. Por isso, faça `git push` antes de abrir o notebook, senão o Colab não vê o código novo.

**Notebook novo:** copie `trilhas/_template.ipynb` (ou `trilhas/_template-deep-learning.ipynb` para a Fase 3), que já vem com a célula de setup.

**GPU:** *Ambiente de execução → Alterar o tipo de ambiente → GPU T4*. Só faz diferença no Deep Learning. O PyTorch já vem instalado no Colab, então não precisa rodar `make torch` localmente.

**Salvar o notebook:** *Arquivo → Salvar uma cópia no GitHub* faz o commit direto no repositório. Depois rode `git pull` na sua máquina.

**Dados e modelos:** o Colab apaga tudo ao reiniciar. Para guardar datasets e checkpoints, monte o Drive:

```python
from estudos import ambiente
ambiente.montar_drive()
ambiente.pasta_dados()     # → MyDrive/estudos-ml/dados no Colab, dados/ localmente
ambiente.pasta_modelos()   # → MyDrive/estudos-ml/modelos no Colab, modelos/ localmente
ambiente.dispositivo()     # → "cuda" com GPU, senão "cpu"
```

## Fluxo de estudo sugerido

1. `make nota` para abrir a nota do dia
2. Leia o README do tópico e estude pelos recursos indicados
3. Implemente em `src/estudos/...` e escreva o teste em `tests/`
4. Compare com a versão do scikit-learn / PyTorch num notebook
5. Marque o checklist em [ROADMAP.md](ROADMAP.md) e faça commit

O progresso geral fica em [ROADMAP.md](ROADMAP.md).
