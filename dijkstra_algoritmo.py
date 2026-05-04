def dijkstra(grafo, origem):
    visitados = set()
    distancia = {}
    predecessor = {}

    for no in grafo:
        distancia[no] = float('inf')
        predecessor[no] = None

    distancia[origem] = 0

    while len(visitados) < len(grafo):
        atual = None
        menor = float('inf')

        for no in grafo:
            if no not in visitados and distancia[no] < menor:
                menor = distancia[no]
                atual = no

        if atual is None:
            break

        visitados.add(atual)

        for vizinho, peso in grafo[atual]:
            if vizinho not in visitados:
                novo_custo = distancia[atual] + peso

                if novo_custo < distancia[vizinho]:
                    distancia[vizinho] = novo_custo
                    predecessor[vizinho] = atual

    return distancia, predecessor


def reconstruir_caminho(predecessor, origem, destino):
    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = predecessor[atual]

    caminho.reverse()

    if caminho[0] == origem:
        return caminho
    else:
        return None


G = {
    'A': [('B', 4), ('C', 5), ('D', 3)],

    'B': [('A', 4), ('E', 8), ('F', 6)],

    'C': [('A', 5), ('E', 5), ('F', 8), ('G', 7)],

    'D': [('A', 3), ('F', 9), ('G', 11)],

    'E': [('B', 8), ('C', 5), ('H', 6), ('I', 9)],

    'F': [('B', 6), ('C', 8), ('D', 9), ('H', 10), ('I', 12)],

    'G': [('C', 7), ('D', 11), ('H', 13), ('I', 3)],

    'H': [('E', 6), ('F', 10), ('G', 13), ('J', 8)],

    'I': [('E', 9), ('F', 12), ('G', 3), ('J', 5)],

    'J': [('H', 8), ('I', 5)]
}


origem = 'A'
destino = 'J'

distancia, predecessor = dijkstra(G, origem)

caminho = reconstruir_caminho(predecessor, origem, destino)

print("Distâncias a partir de A:")
print(distancia)

print("\nPredecessores:")
print(predecessor)

print("\nMenor caminho de A até J:")
print(caminho)

print("\nCusto total:")
print(distancia[destino])