
from abc import ABC, abstractmethod
import numpy as np

class ModeloLinearBase(ABC):
    """
    Classe base abstrata para modelos lineares.
    Define a interface que todos os modelos de regressão devem seguir.
    """
    
    def __init__(self):
        self.coeficientes = None
        self.intercepto = None
        self.residuos = None
        self.fitted_values = None
        
    @abstractmethod
    def ajustar(self, X, y):
        """
        Ajusta o modelo aos dados de treino.
        X: Matriz de features.
        y: Vetor alvo.
        """
        pass
    
    @abstractmethod
    def prever(self, X):
        """
        Realiza previsões com o modelo ajustado.
        X: Matriz de features.
        """
        pass
    
    def calcular_residuos(self, y_real):
        """
        Calcula os resíduos após o ajuste.
        """
        if self.fitted_values is None:
            raise ValueError("Modelo não ajustado. Execute .ajustar() primeiro.")
        return y_real - self.fitted_values
