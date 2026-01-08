import random

def criarIndividuo():
    individuo = list()
    for x in range(3):
        individuo.append(random.randint(1,255))
    return individuo

def criarPopulacao(tamanho):
    populacao = list()
    while len(populacao) < tamanho:
        individuo = criarIndividuo()
        if individuo not in populacao:
            populacao.append(individuo)
    return populacao

populacao = criarPopulacao(5)
print(populacao)