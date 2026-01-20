
import matplotlib.pyplot as plt
import pandas as pd
import os

class GeradorVisComparativo:
    """
    Gera gráficos comparando múltiplos modelos.
    """
    
    def __init__(self, output_dir="graficos"):
        self.output_dir = output_dir
        
    def plotar_comparacao_modelos(self, historico, previsoes_dict, titulo, nome_arquivo="comparativo_modelos.png"):
        """
        previsoes_dict: dicionario {NomeModelo: SeriesPrevisao}
        """
        plt.figure(figsize=(12, 6))
        
        # Histórico recente
        historico_recente = historico.tail(10)
        plt.plot(historico_recente.index, historico_recente.values, label="Histórico (Recente)", color='black', linewidth=2)
        
        cores = ['red', 'green', 'blue', 'orange', 'purple']
        
        for i, (nome, previsao) in enumerate(previsoes_dict.items()):
            cor = cores[i % len(cores)]
            # Conectar
            ultimo_hist = pd.Series([historico_recente.iloc[-1]], index=[historico_recente.index[-1]])
            prev_full = pd.concat([ultimo_hist, previsao])
            
            plt.plot(prev_full.index, prev_full.values, label=f"Previsão {nome}", color=cor, linestyle='--')
            
        plt.title(titulo)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, nome_arquivo))
        plt.close()
