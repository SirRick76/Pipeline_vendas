"""
Módulo responsável pela transformação dos dados.

Contém funções para criar novas variáveis, calcular valores derivados, classificar vendas e extrair informação temporal a partir das datas.

"""

def classificar_venda(valor):
    """
    Classifica uma venda de acordo com o seu valor total.

    Args:
        valor: Valor total da venda
    Returns:
        Classificação da venda
    
    """
    if valor < 500:
        return "Baixo Valor"
    elif valor < 1000:
        return "Valor médio"
    elif valor < 2500:
        return "Valor elevado"
    else:
        return "Valor muito elevado"

def classificar_quantidade(quantidade):
    """
    Classifica uma venda de acordo com a quantidade de produtos.
    
    Args:
        quantidade:Quantidade de produtos vendidos.
    Returns:
        Classificação de quantidade
    """
    if quantidade < 3 :
        return "Pequena"
    elif quantidade <=6:
        return "Média"
    else:
        return "Grande"

def transformar_dados(df):
    """
    Cria novas variáveis a partir dos dados existentes.

    Args:
        df:DataFrame com os dados previamente limpos.
    Returns:
        Dataframe com as novas variáveis criadas.
    """
    #Criar uma cópia do DataFrame
    df= df.copy()

    #Calcular o valor total de cada venda
    df["Valor_Total"]= df["Quantidade"] * df["Preco_Unitario"]

    #Calcular a comissão
    df["Comissao"]= df["Valor_Total"] * 0.05

    #Classificar as vendas pelo valor total
    df["Classificacao_Venda"]=df["Valor_Total"].apply(classificar_venda)

    #Classificar as vendas pela quantidade
    df["Classificacao_Quantidade"]= df["Quantidade"].apply(classificar_quantidade)

    #Extrair variáveis temporais
    df["Ano"]=df["Data_Venda"].dt.year
    df["Mes"]= df["Data_Venda"].dt.month
    df["Dia"]= df["Data_Venda"].dt.day
    df["Trimestre"]= df["Data_Venda"].dt.quarter

    #Criar o nome do dia da semana em português
    dias_semana ={
        0:"Segunda-feira",
        1:"Terça-feira",
        2:"Quarta-feira",
        3:"Quinta-feira",
        4:"Sexta-feira",
        5:"Sábado",
        6:"Domingo"
    }

    df["Dia_Semana"]= df["Data_Venda"].dt.dayofweek.map(dias_semana)

    #Criar o ano e mês no formato de período
    df["Ano_Mes"]=df["Data_Venda"].dt.to_period("M")

    #Criar o nome do mês em português
    meses = {
        1: "Janeiro",
        2: "Fevereiro",
        3: "Março",
        4: "Abril",
        5: "Maio",
        6: "Junho",
        7: "Julho",
        8: "Agosto",
        9: "Setembro",
        10: "Outubro",
        11: "Novembro",
        12: "Dezembro"
    }

    df["Nome_Mes"]=df["Mes"].map(meses)

    print("Transformação dos dados conluída.")
    print(f"Total de coluna: {len(df.columns)}")

    return df