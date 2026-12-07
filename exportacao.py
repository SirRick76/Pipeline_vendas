from pathlib import Path

"""
Módulo responsável pela exportação dos dados.

Contém funções para guardar os dados processados e os resultados das análises em ficheiros CSV
"""

def exportar_dados(df,caminho):
    """
    Exporta um Dataframe para um ficheiro CSV.

    Args:
        df:Dataframe a exportar.
        caminho:Caminho e nome do ficheiro de destino.
    Returns:
        None    
    """

    #Garantir que a pasta de destino existe
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True,exist_ok=True)

    #Exportar o DataFrame para CSV
    df.to_csv(caminho,index=False,encoding="utf-8-sig")
    print(f"Ficheiro exportado com sucesso: {caminho.name}")

def exportar_resultados(df_transformado, vendas_categoria, vendas_cidade,vendas_vendedor,saida):
    """
    Exporta os dados transformados e os resultados das analises

    Args:
        df_transformado:DataFrame com os dados tratados e transformados.
        vendas_categoria:Resultado da análise por categoria.
        vendas_cidade:Resultado da análise por cidade.
        vendas_vendedor:Resultado da análise por vendedor.
        pasta_saida:Pasta onde serão guardados os ficheiros
    Returns:
        None
    """
    #Garantir que a pasta de saíde existe
    pasta_saida=Path(saida)
    pasta_saida.mkdir(parents=True,exist_ok=True)

    #Exportar os dados transformados
    exportar_dados(df_transformado,pasta_saida / "vendas_tratadas.csv")

    #Exportar a análise por categoria
    exportar_dados(vendas_categoria,pasta_saida / "vendas_por_categoria.csv")
    #Exportar a análise por cidade
    exportar_dados(vendas_cidade,pasta_saida / "vendas_por_cidade.csv")
    #Exportar a análise por categoria
    exportar_dados(vendas_vendedor,pasta_saida / "vendas_por_vendedor.csv")

    print("\nExportação dos resultados concluída.")

