
import matplotlib.pyplot as plt
import seaborn as sns
import os
import scipy.stats as stats

class GeradorVisResiduos:
    """
    Gera gráficos de diagnóstico de resíduos.
    """
    
    def __init__(self, output_dir="graficos"):
        self.output_dir = output_dir
        
    def plotar_diagnostico_residuos(self, residuos, nome_arquivo="diagnostico_residuos.png"):
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Resíduos ao longo do tempo
        axes[0, 0].plot(residuos)
        axes[0, 0].set_title("Resíduos no Tempo")
        axes[0, 0].axhline(0, color='red', linestyle='--')
        
        # Histograma (Distribuição)
        sns.histplot(residuos, kde=True, ax=axes[0, 1])
        axes[0, 1].set_title("Histograma de Resíduos")
        
        # Autocorrelação (ACF) - Manual simples
        from statsmodels.graphics.tsaplots import plot_acf
        plot_acf(residuos, ax=axes[1, 0], lags=min(10, len(residuos)//2 - 1))
        
        # QQ-Plot
        stats.probplot(residuos, dist="norm", plot=axes[1, 1])
        axes[1, 1].set_title("QQ-Plot")
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, nome_arquivo))
        plt.close()
