
import scipy.stats as stats
import numpy as np

class TesteHipoteses:
    """
    Módulo para testes de hipóteses estatísticas clássicas.
    """
    
    @staticmethod
    def teste_t_amostras_independentes(amostra1, amostra2):
        """
        Compara médias de duas amostras independentes.
        """
        stat, p_value = stats.ttest_ind(amostra1, amostra2)
        return stat, p_value

    @staticmethod
    def teste_t_pareado(amostra1, amostra2):
        """
        Compara médias de duas amostras pareadas (antes/depois).
        """
        stat, p_value = stats.ttest_rel(amostra1, amostra2)
        return stat, p_value
        
    @staticmethod
    def teste_anova_oneway(*grupos):
        """
        Análise de Variância (ANOVA) para comparar médias de múltiplos grupos.
        """
        stat, p_value = stats.f_oneway(*grupos)
        return stat, p_value
        
    @staticmethod
    def interpretar_pvalor(p_valor, alfa=0.05):
        if p_valor < alfa:
            return "Rejeita H0 (Estatisticamente Significativo)"
        else:
            return "Falha em rejeitar H0 (Não Significativo)"
