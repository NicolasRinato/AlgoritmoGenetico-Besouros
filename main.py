import random

populacao = list()

def criarIndividuo():
    individuo = []
    for x in range(3):
        individuo.append(random.randint(1,255))
    return individuo

def criarPopulacao():
    print("Criar população")


print(populacao)
populacao.append(criarIndividuo())
print(populacao)
