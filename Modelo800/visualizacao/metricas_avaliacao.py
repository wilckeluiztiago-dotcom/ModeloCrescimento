
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error, mean_absolute_error

class MetricasAvaliacao:
    """
    Cálculo de métricas de acurácia para modelos de séries temporais.
    """
    
    @staticmethod
    def calcular_rmse(y_real, y_pred):
        return np.sqrt(mean_squared_error(y_real, y_pred))
    
    @staticmethod
    def calcular_mape(y_real, y_pred):
        return mean_absolute_percentage_error(y_real, y_pred) * 100
        
    @staticmethod
    def calcular_mae(y_real, y_pred):
        return mean_absolute_error(y_real, y_pred)

    @staticmethod
    def gerar_relatorio_metricas(y_real, y_pred):
        return {
            "RMSE": MetricasAvaliacao.calcular_rmse(y_real, y_pred),
            "MAPE (%)": MetricasAvaliacao.calcular_mape(y_real, y_pred),
            "MAE": MetricasAvaliacao.calcular_mae(y_real, y_pred)
        }
