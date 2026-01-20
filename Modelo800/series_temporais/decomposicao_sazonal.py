
from statsmodels.tsa.seasonal import seasonal_decompose, STL
import pandas as pd
import matplotlib.pyplot as plt

class DecomposicaoSazonal:
    """
    Ferramentas para decomposição de séries em Tendência, Sazonalidade e Resíduo.
    """
    
    def __init__(self, serie, periodo=None):
        self.serie = serie
        self.periodo = periodo # Ex: 12 para mensal, 4 para trimestral
        
    def decomposicao_classica(self, modelo='additive'):
        """
        Decomposição clássica (médias móveis).
        """
        resultado = seasonal_decompose(self.serie, model=modelo, period=self.periodo)
        return resultado
    
    def decomposicao_stl(self, periodo=None):
        """
        STL (Seasonal-Trend decomposition using LOESS).
        Mais robusto a outliers.
        """
        p = periodo if periodo else self.periodo
        stl = STL(self.serie, period=p)
        resultado = stl.fit()
        return resultado
