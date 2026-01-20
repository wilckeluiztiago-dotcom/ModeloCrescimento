
import matplotlib.pyplot as plt
import seaborn as sns
import os

class GeradorVisSeries:
    """
    Gera gráficos de séries históricas.
    """
    
    def __init__(self, output_dir="graficos"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
    def plotar_serie_historica(self, df, coluna, titulo, nome_arquivo):
        plt.figure(figsize=(10, 6))
        sns.lineplot(data=df, x=df.index, y=coluna, marker='o', color='darkblue')
        plt.title(titulo, fontsize=14)
        plt.grid(True, alpha=0.3)
        plt.xlabel("Ano")
        plt.ylabel("Valor")
        plt.savefig(os.path.join(self.output_dir, nome_arquivo))
        plt.close()
        
    def plotar_comparativo_multiplo(self, df, colunas, titulo, nome_arquivo):
        plt.figure(figsize=(12, 6))
        for col in colunas:
            plt.plot(df.index, df[col], label=col.upper(), marker='.')
            
        plt.title(titulo, fontsize=14)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(self.output_dir, nome_arquivo))
        plt.close()
