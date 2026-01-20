
# Modelo Estatístico de Previsão de Crescimento do Brasil

**Autor:** Luiz Tiago Wilcke  
**Formação:** Estudante de Estatística - Unisociesc  


---

## Descrição do Projeto

Este projeto desenvolve um sistema modular avançado para a previsão do crescimento econômico brasileiro (PIB). O sistema utiliza dados reais da economia brasileira (1996-2024), integrando modelos estatísticos clássicos e uma abordagem inovadora desenvolvida para este estudo.

## Metodologia e Modelagem

O projeto fundamenta-se na combinação de três abordagens principais:

1.  **Suavização Exponencial (Holt-Winters)**: Para capturar tendências locais e sazonalidades de curto prazo.
2.  **ARIMA (AutoRegressive Integrated Moving Average)**: Para modelagem da estrutura de autocorrelação estocástica linear.
3.  **Modelo Wilcke-Brazil (Nova Série Temporal Avançada)**: Um modelo híbrido desenvolvido pelo autor que combina decomposição espectral de Fourier com Regressão ElasticNet dinâmica.

### Equações Matemáticas

#### 1. Modelo de Regressão Linear Múltipla (Processo Base)
A base para a filtragem de dados macroeconômicos:

$$ y_t = \beta_0 + \beta_1 x_{t,1} + \dots + \beta_k x_{t,k} + \epsilon_t $$

#### 2. Modelo ARIMA(p,d,q)
A componente estocástica é modelada como:

$$ \phi(B) (1-B)^d y_t = \theta(B) \epsilon_t $$

Onde $B$ é o operador de defasagem (Backshift).

#### 3. O Novo Modelo "Wilcke-Brazil"
Este modelo define a série temporal $Y_t$ como uma soma de componentes determinísticos de Fourier (ciclos econômicos de longo prazo) e componentes estocásticos penalizados:

$$ Y_t = \alpha + \sum_{k=1}^{K} \left( \gamma_k \sin\left(\frac{2\pi k t}{P}\right) + \delta_k \cos\left(\frac{2\pi k t}{P}\right) \right) + \mathbf{X}_t \mathbf{\beta}_{penalizado} + \xi_t $$

A estimação de $\mathbf{\beta}$ é realizada minimizando a função objetivo ElasticNet:

$$ \hat{\beta} = \arg\min_{\beta} \left( || y - X\beta ||^2_2 + \lambda_1 ||\beta||_1 + \lambda_2 ||\beta||^2_2 \right) $$

Esta formulação permite capturar ciclos econômicos brasileiros (frequentemente influenciados por fatores externos e políticos cíclicos) enquanto controla o overfitting através da regularização.

## Estrutura do Projeto

O projeto contém aproximadamente 25 módulos organizados em pacotes:

- `dados/`: Carregamento de dados reais (IBGE/BCB) e pré-processamento.
- `estatistica/`: Biblioteca de modelos lineares e testes de hipóteses.
- `series_temporais/`: Implementações de ARIMA, Decomposição e Testes de Estacionariedade.
- `modelo_avancado/`: Implementação core do algoritmo Wilcke-Brazil.
- `visualizacao/`: Geradores de gráficos e relatórios.

## Resultados e Visualizações

O sistema gera automaticamente 10 gráficos analíticos na pasta `graficos/`, incluindo:
- Evolução Histórica (PIB, IPCA)
- Diagnóstico de Resíduos
- Previsões Comparativas (2025-2030)
- Decomposição Série Temporal

## Como Executar

1. Instale as dependências:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn statsmodels
```

2. Execute o script principal:
```bash
python main.py
```

3. Verifique os resultados nas pastas `graficos/` e `resultados/`.

---
*Desenvolvido por Luiz Tiago Wilcke, Estudante de Estatística - Unisociesc.*
