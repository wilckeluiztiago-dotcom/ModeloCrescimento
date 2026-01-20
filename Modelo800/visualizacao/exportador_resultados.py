
import pandas as pd
import os

class ExportadorResultados:
    """
    Exporta previsões e dados processados para CSV.
    """
    
    def __init__(self, output_dir="resultados"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
    def exportar_csv(self, df, nome_arquivo):
        caminho = os.path.join(self.output_dir, nome_arquivo)
        df.to_csv(caminho)
        print(f"Dados exportados para: {caminho}")
