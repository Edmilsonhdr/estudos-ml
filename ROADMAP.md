# Roadmap

Marque `[x]` conforme avança. Cada bloco termina com um **projeto**.

## Fase 1: Matemática (base)

### Álgebra Linear (`trilhas/matematica/01-algebra-linear`)
- [ ] Vetores, produto escalar, normas
- [ ] Matrizes, multiplicação, transposta, inversa
- [ ] Sistemas lineares e eliminação de Gauss
- [ ] Espaços vetoriais, base, posto
- [ ] Autovalores e autovetores
- [ ] SVD e PCA
- [ ] Implementar: `src/estudos/matematica/algebra_linear.py`

### Cálculo (`trilhas/matematica/02-calculo`)
- [ ] Derivadas e regra da cadeia
- [ ] Derivadas parciais e gradiente
- [ ] Jacobiana e Hessiana
- [ ] Implementar: derivada numérica e checagem de gradiente

### Probabilidade e Estatística (`trilhas/matematica/03-probabilidade-estatistica`)
- [ ] Variáveis aleatórias, esperança, variância
- [ ] Distribuições: Bernoulli, Binomial, Normal
- [ ] Teorema de Bayes
- [ ] Máxima verossimilhança (MLE)
- [ ] Testes de hipótese e intervalos de confiança

### Otimização (`trilhas/matematica/04-otimizacao`)
- [ ] Funções convexas
- [ ] Gradiente descendente (batch, estocástico, mini-batch)
- [ ] Momentum, RMSProp, Adam
- [ ] Implementar: `src/estudos/matematica/otimizacao.py`

**Projeto 1:** PCA do zero para comprimir imagens (comparar com `sklearn.decomposition.PCA`)

## Fase 2: Machine Learning clássico

- [ ] Regressão linear (equação normal + gradiente descendente)
- [ ] Regularização: Ridge e Lasso
- [ ] Regressão logística e entropia cruzada
- [ ] k-NN
- [ ] Árvores de decisão, Random Forest, Gradient Boosting
- [ ] K-Means e clustering hierárquico
- [ ] Avaliação: train/val/test, validação cruzada, métricas, viés-variância
- [ ] Feature engineering e pipelines do scikit-learn

**Projeto 2:** Previsão de preço de imóveis (regressão, EDA completa, pipeline)
**Projeto 3:** Classificador de churn ou de crédito (classificação desbalanceada)

## Fase 3: Deep Learning

- [ ] Perceptron e MLP
- [ ] Backpropagation do zero (mini-autograd)
- [ ] PyTorch: tensores, autograd, `nn.Module`, DataLoader
- [ ] Inicialização, BatchNorm, Dropout
- [ ] CNNs
- [ ] RNNs, LSTM
- [ ] Atenção e Transformers
- [ ] Transfer learning e fine-tuning

**Projeto 4:** MLP do zero em NumPy classificando MNIST
**Projeto 5:** CNN em PyTorch com CIFAR-10
**Projeto 6:** Mini-GPT treinado em um texto em português
