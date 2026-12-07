import json
from datetime import datetime
from pathlib import Path
from config import *
from carregar_dados import *
from limpeza import *
from transformacao import *
from analise import *
from validacao import *
from exportacao import *
"""
Módulo responsável pelo processamento em lote

Procura ficheiros CSV na pasta de entrada, identifica os que já foram processados e executa o pipeline sobre os ficheiros novos ou alterados.
"""
def carregar_registo():
    """
    Carrega o registo dos ficheiros já processados.

    Returns:
        dict: Informação dos ficheiros anteriormente processados.
    """
    #Verificar se o ficheiro de controlo já existe
    if FICHEIRO_CONTROLO.exists():
        #Ler o conteúdo do ficheiro JSON
        with open(FICHEIRO_CONTROLO, "r", encoding="utf-8") as ficheiro:
            registo = json.load(ficheiro)
        return registo
    #Se ainda nao existir, devolver um dicionário vazio
    return{}

def guardar_registo(registo):
    """
    Guarda o registo dos ficheiros processados num ficheiro JSON

    Args:
        registo(dict): Informação dos ficheiros processados
    Returns:
        None
    """
    # Garantir que a pasta de controlo existe
    PASTA_CONTROLO.mkdir(parents=True, exist_ok=True)

    # Guardar o registo em formato JSON
    with open(FICHEIRO_CONTROLO, "w", encoding="utf-8") as ficheiro:
        json.dump(
            registo,
            ficheiro,
            indent=4,
            ensure_ascii=False
        )


def obter_informacao_ficheiro(caminho):
    """
    Obtém informação que permite identificar alterações num ficheiro.

    Args:
        caminho (Path): Caminho do ficheiro.

    Returns:
        dict: Tamanho e data de modificação do ficheiro.
    """

    informacao = caminho.stat()

    return {
        "tamanho": informacao.st_size,
        "modificado_ns": informacao.st_mtime_ns
    }


def ficheiro_ja_processado(caminho, registo):
    """
    Verifica se um ficheiro já foi processado e não sofreu alterações.

    Args:
        caminho (Path): Caminho do ficheiro a verificar.
        registo (dict): Registo dos ficheiros processados.

    Returns:
        bool: True se já foi processado e não foi alterado.
    """

    # Obter o registo correspondente ao nome do ficheiro
    dados_registados = registo.get(caminho.name)

    # Se não existir registo, o ficheiro é novo
    if dados_registados is None:
        return False

    # Obter a informação atual do ficheiro
    informacao_atual = obter_informacao_ficheiro(caminho)

    # Comparar o tamanho do ficheiro
    tamanho_igual = (
        dados_registados["tamanho"] == informacao_atual["tamanho"]
    )

    # Comparar a data de modificação
    data_igual = (
        dados_registados["modificado_ns"] == informacao_atual["modificado_ns"]
    )

    # Se ambas as condições forem verdadeiras, o ficheiro não foi alterado
    if tamanho_igual and data_igual:
        return True
    else:
        return False


def processar_ficheiro(caminho_ficheiro):
    """
    Executa todas as etapas do pipeline sobre um ficheiro CSV.

    Args:
        caminho_ficheiro (Path): Caminho do ficheiro a processar.

    Returns:
        bool: True se o processamento terminar com sucesso.
    """

    print(f"\nA processar: {caminho_ficheiro.name}")

    # 1. Carregar os dados
    df = carregar_dados(caminho_ficheiro)

    # 2. Limpar os dados
    df_limpo = limpar_dados(df)

    # 3. Transformar os dados
    df_transformado = transformar_dados(df_limpo)

    # 4. Validar os dados
    dados_validos = validar_dados(df_transformado)
    valores_validos = validar_valores_calculados(df_transformado)

    # Se alguma validação falhar, não continuar
    if not dados_validos or not valores_validos:
        print("O ficheiro não passou nas validações.")
        return False

    # 5. Realizar as análises
    vendas_categoria = analisar_vendas_categoria(df_transformado)
    vendas_cidade = analisar_vendas_cidade(df_transformado)
    vendas_vendedor = analisar_vendas_vendedor(df_transformado)

    # 6. Criar uma pasta de saída para este ficheiro
    pasta_saida_ficheiro = PASTA_SAIDA / caminho_ficheiro.stem

    # 7. Exportar os quatro resultados
    exportar_resultados(
        df_transformado,
        vendas_categoria,
        vendas_cidade,
        vendas_vendedor,
        pasta_saida_ficheiro
    )

    print(f"Processamento concluído: {caminho_ficheiro.name}")

    return True


def executar_pipeline_lote():
    """
    Procura e processa todos os ficheiros CSV da pasta de entrada.

    Os ficheiros já processados e sem alterações são ignorados.
    """

    # Garantir que as pastas necessárias existem
    PASTA_ENTRADA.mkdir(parents=True, exist_ok=True)
    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)
    PASTA_CONTROLO.mkdir(parents=True, exist_ok=True)

    # Carregar o registo dos ficheiros processados
    registo = carregar_registo()

    # Procurar todos os ficheiros CSV na pasta de entrada
    ficheiros = sorted(PASTA_ENTRADA.glob("*.csv"))

    # Inicializar os contadores
    total_processados = 0
    total_ignorados = 0
    total_erros = 0

    print("\n===================================")
    print(" INÍCIO DO PROCESSAMENTO EM LOTE")
    print("===================================")

    print(f"Ficheiros encontrados: {len(ficheiros)}")

    # Percorrer todos os ficheiros encontrados
    for ficheiro in ficheiros:

        # Verificar se o ficheiro já foi processado
        if ficheiro_ja_processado(ficheiro, registo):

            print(f"\nIgnorado: {ficheiro.name} (já processado)")
            total_ignorados += 1
            continue

        try:
            # Executar o pipeline sobre o ficheiro
            sucesso = processar_ficheiro(ficheiro)

            if sucesso:

                # Guardar a informação do ficheiro no registo
                registo[ficheiro.name] = obter_informacao_ficheiro(ficheiro)

                # Acrescentar a data e hora do processamento
                registo[ficheiro.name]["data_processamento"] = (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                )

                # Atualizar o ficheiro de controlo
                guardar_registo(registo)

                total_processados += 1

            else:
                total_erros += 1

        except Exception as erro:

            # Registar o erro e continuar com o ficheiro seguinte
            print(f"\nErro ao processar {ficheiro.name}: {erro}")
            total_erros += 1

    # Apresentar o resumo final
    print("\n===================================")
    print(" RESUMO DO PROCESSAMENTO")
    print("===================================")
    print(f"Ficheiros encontrados:  {len(ficheiros)}")
    print(f"Ficheiros processados:  {total_processados}")
    print(f"Ficheiros ignorados:    {total_ignorados}")
    print(f"Ficheiros com erros:    {total_erros}")
    print("===================================")