# Projeto Colaborativo - Ciencia de Dados
dados_sujos = [10 , " erro ", 20 , 30 , 40 , None , 50 , 15 , " falha ", 25]

def limpar_dados (lista) :
    return [x for x in lista if isinstance(x, (int, float))]

dados_limpos = limpar_dados(dados_sujos)

def calcular_mediana (lista) :
    if not lista:
        return None
        
    dados_ordenados = limpar_dados(dados_sujos)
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

def obter_extremos(dados):

    if len(dados) == 0:
        print("Erro: lista vazia")
        return None

    minimo = min(dados)
    maximo = max(dados)

    return [minimo, maximo]

dados = limpar_dados ( dados_sujos )

print ( f" Dados processados : { dados }")


