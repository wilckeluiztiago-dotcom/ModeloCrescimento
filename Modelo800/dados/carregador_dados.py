
import pandas as pd
import numpy as np
try:
    import yfinance as yf
except ImportError:
    yf = None

import sys
import os

# Adiciona o diretório raiz ao path para importação
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dados.dados_reais import DADOS_HISTORICOS, METADATA

class CarregadorDados:
    """
    Classe responsável por carregar e consolidar dados econômicos do Brasil.
    Prioriza dados oficiais locais (dados_reais.py) e tenta enriquecer com dados de mercado (Yahoo Finance) se disponível.
    """
    
    def __init__(self):
        self.dados = None
        self.metadata = METADATA

    def carregar_dados_historicos(self):
        """
        Carrega os dados estáticos definidos em dados_reais.py e converte para DataFrame.
        """
        print(f"Carregando dados históricos do Brasil ({self.metadata['inicio']}-{self.metadata['fim']})...")
        df = pd.DataFrame(DADOS_HISTORICOS)
        df.set_index("ano", inplace=True)
        self.dados = df
        return df

    def enriquecer_com_yfinance(self):
        """
        Tenta baixar dados do Yahoo Finance (ex: Ibovespa) para complementar.
        Nota: YFinance retorna dados diários, será necessário reamostrar para anual para alinhar.
        """
        if yf is None:
            print("Aviso: biblioteca yfinance não instalada. Pulando enriquecimento de dados.")
            return self.dados
        
        print("Buscando dados complementares via Yahoo Finance (IBOV)...")
        try:
            # Baixar dados do IBOVESPA (^BVSP)
            ibov = yf.download("^BVSP", start="1996-01-01", end="2025-01-01", progress=False)
            
            if not ibov.empty:
                # Reamostragem anual (pegando o valor de fechamento do último dia do ano)
                ibov_anual = ibov['Close'].resample('A').last()
                
                # Ajuste do índice para apenas o ano (inteiro)
                ibov_anual.index = ibov_anual.index.year
                
                # Renomear série
                ibov_anual.name = "ibovespa_pontos"
                
                # Merge com o DataFrame principal
                self.dados = self.dados.join(ibov_anual, how='left')
                
                # Preencher NA iniciais se houver (o ibov começa um pouco depois ou tem gaps) ou forward fill
                self.dados['ibovespa_pontos'] = self.dados['ibovespa_pontos'].ffill()
                
                print("Dados do IBOVESPA integrados com sucesso.")
            else:
                print("Aviso: Nenhum dado retornado do Yahoo Finance.")
                
        except Exception as e:
            print(f"Erro ao baixar dados do Yahoo Finance: {e}")
            
        return self.dados

    def obter_dados_completos(self):
        """
        Método principal para obter o dataset final.
        """
        if self.dados is None:
            self.carregar_dados_historicos()
            # Opcional: enriquecer
            # self.enriquecer_com_yfinance() # Pode ser lento ou falhar sem internet, deixaremos opcional comentável ou try/catch
        
        return self.dados

if __name__ == "__main__":
    loader = CarregadorDados()
    df = loader.carregar_dados_historicos()
    print("\nResumo dos Dados Carregados:")
    print(df.head())
    print(df.tail())
