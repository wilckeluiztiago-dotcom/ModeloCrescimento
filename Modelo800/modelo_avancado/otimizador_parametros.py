
from sklearn.model_selection import ParameterGrid
from sklearn.metrics import mean_squared_error
import numpy as np
from .nova_serie_temporal_avancada import NovaSerieTemporalAvancada

class OtimizadorParametros:
    """
    Otimiza hiperparâmetros do modelo Wilcke-Brazil usando Grid Search.
    """
    
    def __init__(self, dados):
        self.dados = dados
        
    def otimizar(self, grid_params=None):
        if grid_params is None:
            grid_params = {
                'ordem_fourier': [1, 2, 3],
                'alpha': [0.01, 0.1, 1.0],
                'l1_ratio': [0.1, 0.5, 0.9]
            }
            
        melhor_erro = float('inf')
        melhor_params = None
        melhor_modelo = None
        
        # Split simples: Treino (80%) / Validação (20%)
        n = len(self.dados)
        cut = int(n * 0.8)
        treino = self.dados.iloc[:cut]
        validacao = self.dados.iloc[cut:]
        
        print(f"Iniciando otimização com {len(list(ParameterGrid(grid_params)))} combinações...")
        
        for params in ParameterGrid(grid_params):
            try:
                modelo = NovaSerieTemporalAvancada(
                    treino,
                    ordem_fourier=params['ordem_fourier'],
                    alpha=params['alpha'],
                    l1_ratio=params['l1_ratio']
                )
                modelo.ajustar()
                previsao = modelo.prever(len(validacao))
                
                erro = np.sqrt(mean_squared_error(validacao, previsao))
                
                if erro < melhor_erro:
                    melhor_erro = erro
                    melhor_params = params
                    # Reajustar com todos os dados para retornar o modelo final
                    modelo_final = NovaSerieTemporalAvancada(self.dados, **params)
                    modelo_final.ajustar()
                    melhor_modelo = modelo_final
                    
            except Exception as e:
                # Ignorar combinações que falham (ex: convergencia)
                continue
                
        print(f"Otimização concluída. Melhores parâmetros: {melhor_params}, RMSE: {melhor_erro:.4f}")
        return melhor_modelo, melhor_params
