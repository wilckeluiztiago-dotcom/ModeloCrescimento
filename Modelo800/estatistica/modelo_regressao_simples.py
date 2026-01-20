
import numpy as np
from .modelo_linear_base import ModeloLinearBase

class ModeloRegressaoSimples(ModeloLinearBase):
    """
    Implementação manual de Regressão Linear Simples (MQO - Mínimos Quadrados Ordinários).
    y = b0 + b1*x + e
    """
    
    def ajustar(self, X, y):
        # Garante array numpy
        X = np.array(X)
        y = np.array(y)
        
        # Se X for 1D, reshape para (n, 1)
        if len(X.shape) == 1:
            X = X.reshape(-1, 1)
            
        n = len(y)
        x_mean = np.mean(X)
        y_mean = np.mean(y)
        
        # Cálculo manual dos coeficientes (para 1 variável)
        # b1 = sum((xi - x_mean)*(yi - y_mean)) / sum((xi - x_mean)^2)
        numerador = np.sum((X.flatten() - x_mean) * (y - y_mean))
        denominador = np.sum((X.flatten() - x_mean) ** 2)
        
        self.coeficientes = numerador / denominador
        self.intercepto = y_mean - (self.coeficientes * x_mean)
        
        self.fitted_values = self.intercepto + self.coeficientes * X.flatten()
        self.residuos = y - self.fitted_values
        
        return self
        
    def prever(self, X):
        X = np.array(X)
        if self.coeficientes is None:
            raise ValueError("Modelo não ajustado.")
        return self.intercepto + self.coeficientes * X
