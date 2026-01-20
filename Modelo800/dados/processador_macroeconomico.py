
import pandas as pd
import numpy as np

class ProcessadorMacroeconomico:
    """
    Classe responsável pelo pré-processamento e limpeza de dados macroeconômicos.
    """
    
    def __init__(self, df):
        self.df = df.copy()

    def tratar_outliers(self, colunas, metodo='zscore', limite=3.0):
        """
        Identifica e trata outliers nas colunas especificadas.
        Método simples de clipagem baseado em Z-Score.
        """
        for col in colunas:
            if col in self.df.columns:
                dados_col = self.df[col]
                mean = dados_col.mean()
                std = dados_col.std()
                
                limite_superior = mean + limite * std
                limite_inferior = mean - limite * std
                
                # Clipar valores
                self.df[col] = dados_col.clip(lower=limite_inferior, upper=limite_superior)
        return self.df

    def criar_lags(self, colunas, lags=1):
        """
        Cria colunas defasadas (lags) para séries temporais.
        Útil para modelos autoregressivos.
        """
        for col in colunas:
            if col in self.df.columns:
                for i in range(1, lags + 1):
                    self.df[f'{col}_lag{i}'] = self.df[col].shift(i)
        
        # Remove linhas com NaN gerados pelos lags
        self.df.dropna(inplace=True)
        return self.df
