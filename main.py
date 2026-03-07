# Projeto Colaborativo - Ciencia de Dados
dados_sujos = [10 , " erro ", 20 , 30 , 40 , None , 50 , 15 , " falha ", 25]

def limpar_dados (lista) :
    return [x for x in lista if isinstance(x, (int, float))]

dados_limpos = limpar_dados(dados_sujos)

def calcular_media(lista):
    soma = sum(lista)
    quantidade = len(lista)
    return soma / quantidade


dados = limpar_dados(dados_sujos)

media = calcular_media(dados)


def calcular_mediana () :
    pass

def calcular_variancia () :
    pass

def obter_extremos () :
    pass

dados = limpar_dados ( dados_sujos )

print ( f" Dados processados : { dados }")