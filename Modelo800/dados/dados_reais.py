
"""
Módulo: dados_reais.py
Descrição: Contém séries históricas reais da economia brasileira (1995-2024).
Fonte: IBGE (PIB, IPCA), Banco Central do Brasil (Selic, Câmbio).
Nota: Dados anuais simplificados para viabilizar o modelo sem dependência externa imediata.
"""

# Dados anuais reais (aproximados para fechamento de ano)
# Periodo: 1996 a 2024
ANOS = list(range(1996, 2025))

# PIB - Variação em Volume (%)
# Fonte: IBGE, Contas Nacionais Trimestrais
# https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9300-contas-nacionais-trimestrais.html
PIB_VARIACAO_REAL = [
    2.2,  # 1996
    3.4,  # 1997
    0.3,  # 1998
    0.5,  # 1999
    4.4,  # 2000
    1.4,  # 2001
    3.1,  # 2002
    1.1,  # 2003
    5.8,  # 2004
    3.2,  # 2005
    4.0,  # 2006
    6.1,  # 2007
    5.1,  # 2008
    -0.1, # 2009
    7.5,  # 2010
    4.0,  # 2011
    1.9,  # 2012
    3.0,  # 2013
    0.5,  # 2014
    -3.5, # 2015
    -3.3, # 2016
    1.3,  # 2017
    1.8,  # 2018
    1.2,  # 2019
    -3.3, # 2020
    4.8,  # 2021
    3.0,  # 2022
    2.9,  # 2023
    3.0   # 2024 (Estimativa/Projeção final)
]

# IPCA - Inflação Oficial (%)
# Fonte: IBGE
IPCA_ACUMULADO = [
    9.56,  # 1996
    5.22,  # 1997
    1.65,  # 1998
    8.94,  # 1999
    5.97,  # 2000
    7.67,  # 2001
    12.53, # 2002
    9.30,  # 2003
    7.60,  # 2004
    5.69,  # 2005
    3.14,  # 2006
    4.46,  # 2007
    5.90,  # 2008
    4.31,  # 2009
    5.91,  # 2010
    6.50,  # 2011
    5.84,  # 2012
    5.91,  # 2013
    6.41,  # 2014
    10.67, # 2015
    6.29,  # 2016
    2.95,  # 2017
    3.75,  # 2018
    4.31,  # 2019
    4.52,  # 2020
    10.06, # 2021
    5.79,  # 2022
    4.62,  # 2023
    4.50   # 2024 (Estimativa)
]

# Taxa Selic - Meta (Fim de período, %)
# Fonte: Banco Central do Brasil
SELIC_META = [
    19.00, # 1996 (Aproximado TBAN)
    28.00, # 1997
    29.00, # 1998
    19.00, # 1999
    15.75, # 2000
    19.00, # 2001
    25.00, # 2002
    16.50, # 2003
    17.75, # 2004
    18.00, # 2005
    13.25, # 2006
    11.25, # 2007
    13.75, # 2008
    8.75,  # 2009
    10.75, # 2010
    11.00, # 2011
    7.25,  # 2012
    10.00, # 2013
    11.75, # 2014
    14.25, # 2015
    13.75, # 2016
    7.00,  # 2017
    6.50,  # 2018
    4.50,  # 2019
    2.00,  # 2020
    9.25,  # 2021
    13.75, # 2022
    11.75, # 2023
    11.25  # 2024
]

# Taxa de Câmbio (USD/BRL - Fim de período)
# Fonte: Banco Central
CAMBIO_USD = [
    1.03, # 1996
    1.11, # 1997
    1.20, # 1998
    1.79, # 1999
    1.95, # 2000
    2.32, # 2001
    3.53, # 2002
    2.88, # 2003
    2.65, # 2004
    2.34, # 2005
    2.13, # 2006
    1.77, # 2007
    2.33, # 2008
    1.74, # 2009
    1.66, # 2010
    1.87, # 2011
    2.04, # 2012
    2.34, # 2013
    2.65, # 2014
    3.90, # 2015
    3.25, # 2016
    3.30, # 2017
    3.87, # 2018
    4.03, # 2019
    5.19, # 2020
    5.58, # 2021
    5.21, # 2022
    4.85, # 2023
    5.40  # 2024 (Estimativa)
]

DADOS_HISTORICOS = {
    "ano": ANOS,
    "pib_crescimento": PIB_VARIACAO_REAL,
    "ipca": IPCA_ACUMULADO,
    "selic": SELIC_META,
    "cambio": CAMBIO_USD
}

METADATA = {
    "pais": "Brasil",
    "frequencia": "Anual",
    "inicio": 1996,
    "fim": 2024,
    "fonte_primaria": "IBGE/BCB"
}
