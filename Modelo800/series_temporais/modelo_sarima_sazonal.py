
from statsmodels.tsa.statespace.sarimax import SARIMAX
from .serie_temporal_base import SerieTemporalBase
import warnings

class ModeloSarimaSazonal(SerieTemporalBase):
    """
    Modelo Seasonal ARIMA com variáveis exógenas opcionais (SARIMAX).
    """
    
    def ajustar(self, order=(1,1,1), seasonal_order=(1,1,1,12), exog=None):
        """
        Ajusta modelo SARIMA.
        """
        # Suprimir warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.modelo = SARIMAX(
                self.dados,
                exog=exog,
                order=order,
                seasonal_order=seasonal_order,
                enforce_stationarity=False,
                enforce_invertibility=False
            )
            self.modelo_ajustado = self.modelo.fit(disp=False)
            
        return self.modelo_ajustado

    def prever(self, passos_futuros, exog_futuro=None):
        if self.modelo_ajustado is None:
            raise ValueError("Modelo não ajustado.")
        
        return self.modelo_ajustado.get_forecast(steps=passos_futuros, exog=exog_futuro).predicted_mean
