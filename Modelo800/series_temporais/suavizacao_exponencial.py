
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from .serie_temporal_base import SerieTemporalBase

class SuavizacaoExponencial(SerieTemporalBase):
    """
    Modelo Holt-Winters para Suavização Exponencial.
    """
    
    def ajustar(self, seasonal_periods=None, trend='add', seasonal='add'):
        """
        Ajusta o modelo Holt-Winters.
        """
        self.modelo = ExponentialSmoothing(
            self.dados,
            seasonal_periods=seasonal_periods,
            trend=trend,
            seasonal=seasonal,
            initialization_method="estimated"
        )
        self.modelo_ajustado = self.modelo.fit()
        return self.modelo_ajustado

    def prever(self, passos_futuros):
        if self.modelo_ajustado is None:
            raise ValueError("Modelo não ajustado.")
        
        return self.modelo_ajustado.forecast(passos_futuros)
