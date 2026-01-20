
"""
Módulo: constantes_brasil.py
Contém constantes e configurações específicas para o Brasil.
"""

MOEDA = "BRL"
PAIS = "Brasil"

# Metas de Inflação Históricas (Simplificado)
META_INFLACAO = 4.5  # Centro da meta tradicional

# UFs (Estados)
ESTADOS = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA",
    "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN",
    "RS", "RO", "RR", "SC", "SP", "SE", "TO"
]

# Feriados Nacionais Fixos (Exemplo para dias úteis)
FERIADOS_NACIONAIS = [
    "01-01", # Confraternização Universal
    "04-21", # Tiradentes
    "05-01", # Dia do Trabalho
    "09-07", # Independência
    "10-12", # Nossa Senhora Aparecida
    "11-02", # Finados
    "11-15", # Proclamação da República
    "12-25"  # Natal
]

CONFIG_GRAFICOS = {
    "style": "seaborn-v0_8-darkgrid",
    "figsize": (12, 6),
    "cor_primaria": "#009c3b", # Verde Bandeira
    "cor_secundaria": "#ffdf00", # Amarelo Bandeira
    "cor_terciaria": "#002776", # Azul Bandeira
    "fonte": "Arial"
}
