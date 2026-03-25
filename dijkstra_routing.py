import numpy as np
import os 

#--------------------------------função melhorcaminho (Dijkstra)-----------------------------------------#

def melhorcaminho(matriz, origem, n):
    visitado = [False] * n  # Lista para rastrear quais roteadores foram visitados

    distancias = [float('inf')] * n  # Lista para armazenar as distâncias mínimas temporárias que é infinitas 

    origem_index = roteadorNome.index(origem)  # Obtém a posição da origem na lista de roteadores

    distancias[origem_index] = 0  # Distância da origem para ela mesma é zero

    caminho = [[] for i in range(n)]  # Lista para rastrear o caminho percorrido até cada roteador

    for i in range(n):
        # Encontrando o vértice não visitado com a menor distância
        vertice_atual = min((distancias[v], v) for v in range(n) if not visitado[v])[1]

        # Marcando o vértice como visitado
        visitado[vertice_atual] = True

        # Atualizando as distâncias dos vizinhos
        for vizinho in range(n):
            if not visitado[vizinho] and matriz[vertice_atual, vizinho, 0] == 1:  # Se não visitado e há uma ligação
                nova_distancia = distancias[vertice_atual] + matriz[vertice_atual, vizinho, 1]

                if nova_distancia < distancias[vizinho]:
                    distancias[vizinho] = nova_distancia

                    # Adiciona v no caminho feito da origem até outro roteador
                    caminho[vizinho] = caminho[vertice_atual] + [roteadorNome[vertice_atual]] 

    # Exibindo as distâncias mínimas
    for i, distancia in enumerate(distancias):
        if i != origem_index:  # Evita mostrar a distância mínima de u para u já que é um auto roteador ;)
            destino = roteadorNome[i]
            caminho_completo = caminho[i] + [destino]
            print(f'\n Distância mínima de {roteadorNome[origem_index]} para {destino}: {distancia} \n Caminho: {caminho_completo}')
            



#--------------------------------pedindo a quantidade de roteadores e nomeando-os, e inicializando a matriz----------------------#

n = int(input("\n Digite a quantidade de roteadores: "))

linhascomlista = [[0,0]]*n

matriz = np.array ([linhascomlista]*n)

roteadorNome = []
nome = ""

for i in range(n):
    nome = (input(f"\n Digite o nome o roteador [{i}]:"))
    roteadorNome.append(nome)


#-------------------------------preenchendo a matriz--------------------------------------#
for l in range(0,n):
    for c in range(l,n):
        if (l != c): # caso não seja um autoroteador.
            ligação = int(input(f"\n Digite (1) caso exista ligação direta entre {roteadorNome[l]} e {roteadorNome[c]} ou (0) caso contrário: "))
            while ligação != 1 and ligação != 0: #validação.
                print("\n Valor incorreto! Digite novamente: ")
                ligação = int(input(f"\n Digite (1) caso exista ligação direta entre {roteadorNome[l]} e {roteadorNome[c]} ou (0) caso contrário: "))
            matriz[l,c,0] = ligação
            matriz[c,l,0] = ligação
            if (ligação): # se tiver uma ligação (1) será pedido o custo ao usúario.
                custo = int(input(f"\n Digite o custo para ir de {roteadorNome[l]} a {roteadorNome[c]}: "))
                matriz[l,c,1] = custo # preenchimento bidirecional dos roteadores ex :1-2 , 2-1.
                matriz[c,l,1] = custo
            else:
                matriz[l,c,1] = -1
                matriz[c,l,1] = -1
        else:
            matriz[l,c,0] = 1 #caso l = c ou seja autoroteador, teremos 1 representando a ligação direta e 0 será seu custo.
            matriz[c,l,1] = 0

print("\n Grafo: \n")
print(matriz)

#---------------------------pedindo ao usúario o roteador de origem---------------------------#
origem = input("\n Digite o roteador de origem: ")

melhorcaminho(matriz, origem, n)   # inicializando a função melhor caminho(Dijkstra) sobre a matriz dada e a origem fornecida.             

#perguntando se o usuário quer sair ou ver a partir de outro roteador de origem.
deseja_outro_roteador = int(input(f"\n Se deseja verificar outro roteador digite (1), se deseja sair digite (0): "))

while deseja_outro_roteador == 1:
    origem = input("\n Digite o roteador de origem: ")
    melhorcaminho(matriz, origem, n) 

    deseja_outro_roteador = int(input(f"\n Se deseja verificar outro roteador digite (1), se deseja sair digite (0): "))
else:
    os.system('cls') # limpando a telinha né :)
    print("\n Valeu! até a proxima ;-;")
    quit()


