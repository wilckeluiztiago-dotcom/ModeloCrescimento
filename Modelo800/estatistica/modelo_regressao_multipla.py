
import numpy as np
from .modelo_linear_base import ModeloLinearBase

class ModeloRegressaoMultipla(ModeloLinearBase):
    """
    Implementação de Regressão Linear Múltiplas via Equação Normal (Matricial).
    beta = (X'X)^-1 X'y
    """
    
    def ajustar(self, X, y):
        X = np.array(X)
        y = np.array(y)
        
        # Adiciona coluna de 1s para o intercepto
        ones = np.ones((X.shape[0], 1))
        X_b = np.c_[ones, X]
        
        # Equação Normal
        # theta = inv(X_b.T @ X_b) @ X_b.T @ y
        try:
            theta_best = np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)
        except np.linalg.LinAlgError:
            print("Erro: Matriz singular, usando pseudo-inversa.")
            theta_best = np.linalg.pinv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)
            
        self.intercepto = theta_best[0]
        self.coeficientes = theta_best[1:]
        
        self.fitted_values = X_b.dot(theta_best)
        self.residuos = y - self.fitted_values
        
        return self

    def prever(self, X):
        X = np.array(X)
        # Adiciona coluna de 1s
        ones = np.ones((X.shape[0], 1))
        X_b = np.c_[ones, X]
        
        # Reconstrói vetor theta (intercepto + coefs)
        theta = np.r_[self.intercepto, self.coeficientes]
        
        return X_b.dot(theta)
