"""
Módulo responsável pela validação dos dados.

Contém funções para verificar a qualidade e a consistência dos dados após as etapas de limpeza e transformação
"""

def validar_dados(df):
    """
    Verifica se o DataFrame cumpre as regras gerais de qualidade dos dados.

    Args:
        df: DataFrame com os dados transformados.
    Returns:
        True se todas as validações forem aprovadas.
        False caso contrário
    """
    #Inicializar o resultado da validação
    valido = True

    print("\n --- VALIDAÇÃO GERAL DOS DADOS ---")

    #Verificar se existem valores em falta
    if df.isna().sum().sum() == 0:
        print("OK - Não existem valores em falta.")
    else:
        print("ERRO - Existem valores em falta.")
        valido = False
    #Verificar se existem registo totalmente duplicados
    if not df.duplicated().any():
        print("OK- Não existem registos duplicados.")
    else:
        print("ERRO - Existem registos duplicados.")
        valido = False
    #Verificar se as quantidades são superiores a zero
    if(df["Quantidade"]>0).all():
        print("OK-Todas as quantidades são superiores a zero")
    else:
        print("ERRO - Existem quantidades iguais ou inferiores a zero.")
        valido = False
    #Verificar se os precos unitários não são negativos
    if(df["Preco_Unitario"]>=0).all():
            print("OK-Os precos unitários são válidos")
    else:
        print("ERRO - Existem preços unitários negativos.")
        valido = False
    #Verificar se as datas são válidas
    if(df["Data_Venda"]).notna().all():
            print("OK-Todas as datas de venda são válidas")
    else:
        print("ERRO - Existem datas de venda inválidas.")
        valido = False
    return valido

def validar_valores_calculados(df):
    """
    Verifica se os valores totais e as comissões foram calculadas corretamente 
    
    Args:
        df:DataFrame com os dados transformados
    Returns:
        True se os calculos estiverem corretos
        False caso contrario 
    """
    #Inicializar o resultado da validação
    valido=True
    print("\n --- VALIDAÇÃO DOS CÁLCULOS ---")

    #Calcular novamente o valor total esperado
    valor_esperado = df["Quantidade"] * df["Preco_Unitario"]

    #Comparar com a coluna Valor_Total
    if df["Valor_Total"].equals(valor_esperado):
        print("OK - Os valores totais estão corretos")
    else:
        print("ERRO - Existem valores totais incorretos.")
        valido=False
    #Calcular novamente a comissao esperada
    comissao_esperada = df["Valor_Total"] * 0.05
    
    #Comparar com a coluna Comissao
    if df["Comissao"].equals(comissao_esperada):
        print("OK - As comissoes estão corretas")
    else:
        print("ERRO - Existem comissões incorretas.")
        valido=False
    return valido