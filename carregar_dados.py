import pandas as pd

def carregar_dados(caminho):
    """
    Importa os dados de um ficheiro CSV

    Args:
        caminho: Caminho do ficheiro CSV a importar.
    Returns:
        Dataframe com os dados importados
    """
    #Importar os dados do ficheiro CSV
    df = pd.read_csv(caminho)
    #Apresentar a informação sobre a importação
    print("Dados importados com sucesso")
    print(f"Registos importados : {len(df)}")
    #Devolver o DataFrame
    return df