
import numpy as np
from scipy import stats

class AnaliseResiduos:
    """
    Ferramentas para validação de pressupostos de modelos lineares.
    """
    
    def __init__(self, residuos):
        self.residuos = residuos
        
    def teste_normalidade_shapiro(self):
        """
        Realiza teste Shapiro-Wilk para normalidade.
        H0: Dados seguem distribuição normal.
        """
        stat, p_value = stats.shapiro(self.residuos)
        resultado = "Normal" if p_value > 0.05 else "Não Normal"
        return {
            "teste": "Shapiro-Wilk",
            "estatistica": stat,
            "p_valor": p_value,
            "conclusao": resultado
        }
        
    def teste_homocedasticidade_breusch_pagan(self):
        """
        Nota: Teste simplificado ou placeholder, pois BP requer matriz X.
        Usaremos um teste simples de correlação rankeada entre resíduos absolutos e tempo/índice
        como proxy simples para heterocedasticidade condicional no tempo.
        """
        # Proxy simples: Correlação entre tempo e erro quadrático
        tempo = np.arange(len(self.residuos))
        res_quad = self.residuos ** 2
        corr, p_value = stats.spearmanr(tempo, res_quad)
        
        return {
            "teste": "Pseudo-Breusch-Pagan (Spearman Tempo x Erro^2)",
            "correlacao": corr,
            "p_valor": p_value,
            "conclusao": "Heterocedasticidade detectada" if p_value < 0.05 else "Homocedástico"
        }

    def diagnostico_completo(self):
        return {
            "normalidade": self.teste_normalidade_shapiro(),
            "homocedasticidade": self.teste_homocedasticidade_breusch_pagan()
        }
