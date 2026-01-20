
import os
import datetime

class RelatorioEstatistico:
    """
    Gera relatórios textuais dos resultados.
    """
    
    def __init__(self, output_dir="resultados"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
    def gerar_relatorio_final(self, metricas, conclusoes):
        texto = []
        texto.append("# Relatório Final: Modelo de Crescimento do Brasil")
        texto.append("-" * 50)
        texto.append(f"Data de Geração: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        texto.append("Autor: Luiz Tiago Wilcke")
        texto.append("Afiliação: Estudante de Estatística - Unisociesc")
        texto.append("-" * 50)
        texto.append("\n## 1. Resumo das Métricas de Performance (Teste 2020-2024)")
        
        for modelo, met in metricas.items():
            texto.append(f"\n### Modelo: {modelo}")
            for k, v in met.items():
                if isinstance(v, (int, float)):
                    texto.append(f"- {k}: {v:.4f}")
                else:
                    texto.append(f"- {k}: {v}")
                
        texto.append("\n## 2. Conclusões Estatísticas")
        texto.append(conclusoes)
        
        texto.append("\n## 3. Metodologia")
        texto.append("Utilizou-se uma abordagem híbrida combinando modelos lineares clássicos, ARIMA e a Nova Série Temporal Avançada (Wilcke-Brazil) baseada em Fourier e Regressão Penalizada.")
        
        caminho = os.path.join(self.output_dir, "relatorio_final.txt")
        with open(caminho, "w", encoding='utf-8') as f:
            f.write("\n".join(texto))
            
        print(f"Relatório gerado em: {caminho}")
