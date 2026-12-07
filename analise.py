"""
Módulo responsável pela análise dos dados.

Contém funções para calcular indicadores gerais e elaborar resumos das vendas por diferentes dimensões
"""

def resumo_geral(df):
    """
    Calcula indicadores gerais das vendas.

    Args:
        df:DataFrame com os dados transformados
    Returns:
        Dicionário com os principais indicadores
    
    """
    resumo = {
        "Total de vendas": len(df),
        "Valor Total": df["Valor_Total"].sum(),
        "Quantidade vendida": df["Quantidade"].sum(),
        "Valor médio por venda": df["Valor_Total"].mean()
    }
    return resumo

def analisar_vendas_categoria(df):
    """
    Analisa as vendas por categoria de produto.

    Args:
        df:DataFrame com os dados transformados
    Returns:
        DataFrame com os indicadores por categoria
    
    """
    resultado = df.groupby("Categoria").agg(
        Total_Vendas = ("ID_Venda", "count"),
        Quantidade_Vendida=("Quantidade", "sum"),
        Valor_Total=("Valor_Total","sum")

    ).reset_index()
    return resultado

def analisar_vendas_cidade(df):
    """
    Analisa as vendas por cidade.

    Args:
        df:DataFrame com os dados transformados
    Returns:
        DataFrame com os indicadores por cidade
    
    """
    resultado = df.groupby("Cidade").agg(
        Total_Vendas = ("ID_Venda", "count"),
        Valor_Total=("Valor_Total","sum")

    ).reset_index()
    return resultado

def analisar_vendas_vendedor(df):
    """
    Analisa as vendas por vendedor.

    Args:
        df:DataFrame com os dados transformados
    Returns:
        DataFrame com os indicadores por vendedor
    
    """
    resultado = df.groupby("Categoria").agg(
        Total_Vendas = ("ID_Venda", "count"),
        Quantidade_Vendida=("Quantidade", "sum"),
        Valor_Total=("Valor_Total","sum"),
        Comissao_Total = ("Comissao","sum")

    ).reset_index()
    return resultado 