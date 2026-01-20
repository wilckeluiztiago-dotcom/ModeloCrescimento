
import numpy as np
import pandas as pd
from sklearn.model_selection import TimeSeriesSplit

class ValidacaoCruzadaTemporal:
    """
    Realiza validação cruzada para séries temporais.
    """
    
    def __init__(self, n_splits=3):
        self.tscv = TimeSeriesSplit(n_splits=n_splits)
        
    def executar(self, modelo_class, dados, **kwargs):
        scores = []
        
        # O sklearn TimeSeriesSplit trabalha com indices inteiros do array
        X = dados.values
        
        # Ajuste para modelos que esperam Series/DataFrame com index
        is_pandas = isinstance(dados, (pd.Series, pd.DataFrame))
        
        for train_index, test_index in self.tscv.split(X):
            if is_pandas:
                # Recuperar sub-séries mantendo o índice original
                treino = dados.iloc[train_index]
                teste = dados.iloc[test_index]
            else:
                treino = X[train_index]
                teste = X[test_index]
            
            # Instanciar e treinar modelo
            # Assume que a classe do modelo tem a mesma assinatura __init__(dados, **kwargs)
            modelo = modelo_class(treino, **kwargs)
            try:
                modelo.ajustar()
                previsao = modelo.prever(len(teste))
                
                # Calcular erro (RMSE simples)
                # Alinhamento pode ser necessário dependendo do retorno do prever
                if isinstance(previsao, pd.Series):
                    y_pred = previsao.values
                else:
                    y_pred = previsao
                    
                if is_pandas:
                    y_true = teste.values
                else:
                    y_true = teste
                    
                rmse = np.sqrt(np.mean((y_true - y_pred)**2))
                scores.append(rmse)
            except Exception as e:
                print(f"Erro no fold: {e}")
                
        return np.mean(scores), scores
