# Projeto Colaborativo - Ciencia de Dados
dados_sujos = [10 , " erro ", 20 , 30 , 40 , None , 50 , 15 , " falha ", 25]

def limpar_dados (lista) :
    return [x for x in lista if isinstance(x, (int, float))]

dados_limpos = limpar_dados(dados_sujos)

def calcular_mediana (lista) :
    if not lista:
        return None
    
    dados_ordenados = sorted(lista)
    n = len(dados_ordenados)
    meio = n // 2
    
    # Caso ímpar
    if n % 2 != 0:
        return dados_ordenados[meio]
    
    # Caso par
    return (dados_ordenados[meio - 1] + dados_ordenados[meio]) / 2
  
def calcular_media(lista):
    soma = sum(lista)
    quantidade = len(lista)
    return soma / quantidade

dados = limpar_dados(dados_sujos)
media = calcular_media(dados)

def calcular_variancia () :
    pass

def obter_extremos () :
    pass

dados = limpar_dados ( dados_sujos )

print ( f" Dados processados : { dados }")