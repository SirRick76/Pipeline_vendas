from pathlib import Path

#TRABALHAR CAMINHOS E PASTAS

#identificar a pasta principal do projeto

PASTA_PROJETO = Path(__file__).resolve().parent

#identificar o caminho do ficheiro

FICHEIRO_ENTRADA = (PASTA_PROJETO/"Dados"/"Entrada"/"Vendas_de_uma_loja.csv")

#caminho de saida

PASTA_SAIDA = (PASTA_PROJETO/"Dados"/"Saida")