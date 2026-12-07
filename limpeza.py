import pandas as pd

"""
Módulo responsável pela limpeza dos dados.

Contém funções para tratar valores em falta, remover registos duplicados, corrigir inconsistências e preparar os dados para as etapas seguintes do pipeline

"""

def limpar_dados(df):
    """
    Executa operações de limpeza e preparação dos dados.

    Args:
        df:DataFrame com os dados originais das vendas.
    Returns: 
        DataFrame com os dados limpos

    """
    #Criar uma cópia para preservar o DataFrame original
    df = df.copy()

    #Tratar valores em falta
    df["Produto"]= df["Produto"].fillna("Não identificado")
    df["Categoria"]= df["Categoria"].fillna("Não identificada")
    df["Cliente"]= df["Cliente"].fillna("Não identificado")
    df["Cidade"]= df["Cidade"].fillna("Não identificada")
    df["Observacoes"]= df["Observacoes"].fillna("Sem observações")

    #Remover registos totalmente duplicados
    df= df.drop_duplicates()

    #Corrigir espaços desnecessários e capitalização
    df["Cidade"] = df["Cidade"].str.strip().str.title()

    #Corrigir a grafia de Setúbal
    df["Cidade"] = df["Cidade"].replace("Setubal", "Setúbal")

    #Remover espacos desnecessários nas observações
    df["Observacoes"]= df["Observacoes"].str.strip()

    #Converter a coluna Data_Venda para o tipo data
    df["Data_Venda"] = pd.to_datetime(
        df["Data_Venda"],
        dayfirst=True
    )

    #Converter o identificador da venda para texto
    df["ID_Venda"] = df["ID_Venda"].astype(str)

    print("Limpeza dos dados concluída.")
    print(f"Registos após a limpeza: {len(df)}")

    return df
