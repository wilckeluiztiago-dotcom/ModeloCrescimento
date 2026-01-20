
from statsmodels.tsa.stattools import adfuller, kpss
import pandas as pd

class TesteEstacionariedade:
    """
    Testes estatísticos para verificar se uma série temporal é estacionária.
    """
    
    @staticmethod
    def teste_adf(serie):
        """
        Augmented Dickey-Fuller Test.
        H0: A série possui raiz unitária (não é estacionária).
        H1: A série é estacionária.
        """
        resultado = adfuller(serie.dropna())
        stat = resultado[0]
        p_valor = resultado[1]
        
        return {
            "teste": "ADF",
            "estatistica": stat,
            "p_valor": p_valor,
            "conclusao": "Estacionária" if p_valor < 0.05 else "Não Estacionária",
            "critical_values": resultado[4]
        }

    @staticmethod
    def teste_kpss(serie):
        """
        Kwiatkowski-Phillips-Schmidt-Shin Test.
        H0: A série é estacionária.
        H1: A série possui raiz unitária.
        """
        # statsmodels kpss pode lançar warnings de interpolação
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            stat, p_valor, lags, crit = kpss(serie.dropna(), regression='c', nlags="auto")
        
        return {
            "teste": "KPSS",
            "estatistica": stat,
            "p_valor": p_valor,
            "conclusao": "Estacionária" if p_valor > 0.05 else "Não Estacionária"
        }
