# Projeto Colaborativo - Ciencia de Dados
dados_sujos = [10 , " erro ", 20 , 30 , 40 , None , 50 , 15 , " falha ", 25]

def limpar_dados () :
# Retorne uma lista apenas com int ou float
    pass
def calcular_media () :
    pass

def calcular_mediana () :
    pass

def calcular_variancia (var) :
    dados = []
    #media dos valores da lista
    media = sum(dados) / len(dados)
    #valor-media
    soma = 0
    for i in dados:
        soma+=(i-media)**2
    variancia = soma / (len(dados) - 1)
    return variancia


dados = limpar_dados ( dados_sujos )

print ( f" Dados processados : { dados }")


