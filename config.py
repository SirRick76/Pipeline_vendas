from pathlib import Path

#TRABALHAR CAMINHOS E PASTAS

#identificar a pasta principal do projeto

PASTA_PROJETO = Path(__file__).resolve().parent

#identificar o caminho do ficheiro original 

FICHEIRO_ENTRADA = (PASTA_PROJETO/"Dados"/"Entrada"/"Vendas_de_uma_loja.csv")

#pasta onde vao ser colocados os ficheiros

PASTA_ENTRADA = (PASTA_PROJETO/"dados"/"Entrada")


#caminho de saida

PASTA_SAIDA = (PASTA_PROJETO/"Dados"/"Saida")

#Pasta onde será guardado o histórico de processamento
PASTA_CONTROLO =(PASTA_PROJETO / "dados" / "Controlo")

#Ficheiro JSON que regista os CSV já processados

FICHEIRO_CONTROLO = PASTA_CONTROLO / "ficheiros_processados.json"
