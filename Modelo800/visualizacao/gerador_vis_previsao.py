
import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd

class GeradorVisPrevisao:
    """
    Gera gráficos de previsões futuras.
    """
    
    def __init__(self, output_dir="graficos"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
    def plotar_previsao(self, historico, previsao, titulo, nome_arquivo, label_historico="Histórico", label_previa="Previsão"):
        plt.figure(figsize=(12, 6))
        
        # Plot Histórico
        plt.plot(historico.index, historico.values, label=label_historico, color='blue', marker='o')
        
        # Conectar visualmente o ultimo ponto do historico ao primeiro da previsao
        ultimo_hist = pd.Series([historico.iloc[-1]], index=[historico.index[-1]])
        previsao_full = pd.concat([ultimo_hist, previsao])
        
        # Plot Previsão
        plt.plot(previsao_full.index, previsao_full.values, label=label_previa, color='red', linestyle='--', marker='x')
        
        # Intervalo de confiança (cosmético simples se não fornecido)
        # plt.fill_between(previsao.index, previsao - std, previsao + std, color='red', alpha=0.2)
        
        plt.title(titulo, fontsize=14)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, nome_arquivo))
        plt.close()
