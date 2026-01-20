
from statsmodels.tsa.arima.model import ARIMA
from .serie_temporal_base import SerieTemporalBase
import warnings

class ModeloArimaClassico(SerieTemporalBase):
    """
    Modelo AutoRegressive Integrated Moving Average (ARIMA).
    """
    
    def ajustar(self, p=1, d=1, q=1):
        """
        Ajusta um modelo ARIMA(p,d,q).
        """
        # Suprimir warnings de convergencia para limpeza do output
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.modelo = ARIMA(self.dados, order=(p, d, q))
            self.modelo_ajustado = self.modelo.fit()
            
        return self.modelo_ajustado

    def prever(self, passos_futuros):
        if self.modelo_ajustado is None:
            raise ValueError("Modelo não ajustado.")
        
        return self.modelo_ajustado.forecast(steps=passos_futuros)
