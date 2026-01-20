
import pandas as pd
import numpy as np

class TransformadorDados:
    """
    Utilitários para transformação de dados estatísticos.
    """
    
    @staticmethod
    def normalizar_min_max(serie):
        """
        Normaliza uma série para o intervalo [0, 1].
        """
        return (serie - serie.min()) / (serie.max() - serie.min())

    @staticmethod
    def padronizar_zscore(serie):
        """
        Padroniza uma série (Média 0, Desvio Padrão 1).
        """
        return (serie - serie.mean()) / serie.std()

    @staticmethod
    def log_retorno(serie):
        """
        Calcula o log-retorno: ln(Pt / Pt-1).
        Útil para estabilizar variância em séries financeiras.
        """
        return np.log(serie / serie.shift(1)).dropna()

    @staticmethod
    def diferenca(serie, ordem=1):
        """
        Calcula a diferença de ordem n.
        Útil para remover tendência.
        """
        return serie.diff(ordem).dropna()
