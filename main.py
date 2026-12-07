from config import *
from carregar_dados import *
from limpeza import *
from transformacao import *
from analise import *
from exportacao import *
from validacao import *


print(FICHEIRO_ENTRADA)
print("*"*100)
df= carregar_dados(FICHEIRO_ENTRADA)

df_limpo= limpar_dados(df)
print(df_limpo.info())
print(df_limpo.head())
print("*"*100)

df_transformado=transformar_dados(df_limpo)
print("*"*100)

resumo = resumo_geral(df_transformado)
for indicador, valor in resumo.items():
    print(f"{indicador}:{valor}")

#analise por categoria
vendas_categoria = analisar_vendas_categoria(df_transformado)
print(vendas_categoria)

#analise por cidade
vendas_cidade = analisar_vendas_cidade(df_transformado)
print(vendas_cidade)

#analise por vendedor
vendas_vendedor = analisar_vendas_vendedor(df_transformado)
print(vendas_vendedor)

print("*"*100)

#avaliar a qualidade geral dos dados
dados_validos = validar_dados(df_transformado)
#avaliar a qualidade dos valores calculados
calculos_validos= validar_valores_calculados(df_transformado)

if dados_validos and calculos_validos:
    print("\n Validação concluida: todos os testes aprovados")
else:
    print("\n Validação concluida: foram encontrados problemas")

#Exportar os dados e os resultados das análises
if dados_validos and calculos_validos:
    exportar_resultados(
        df_transformado,
        vendas_categoria,
        vendas_cidade,
        vendas_vendedor,
        PASTA_SAIDA
    )
else: print("Exportação cancelada: existem problemas nos dados.")