
from abc import ABC, abstractmethod
import pandas as pd
import numpy as np

class SerieTemporalBase(ABC):
    """
    Classe base para modelos de séries temporais.
    """
    
    def __init__(self, dados):
        """
        dados: pd.Series com DateTimeIndex
        """
        self.dados = dados
        self.modelo_ajustado = None
    
    @abstractmethod
    def ajustar(self):
        pass
    
    @abstractmethod
    def prever(self, passos_futuros):
        pass
