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
        Menor = float('inf')

        for no in grafo:
            if no not in visitados and distancia[no] < Menor:
                Menor = distancia[no]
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

G = {
    1: [(3, 5), (2, 6), (4, 4)],
    2: [(1, 6), (4, 1), (5, 9)],
    3: [(1, 5), (4, 3), (7, 6)],
    4: [(1, 4), (2, 1), (3, 3), (5, 5), (6, 7), (7, 2)],
    5: [(2, 9), (4, 5), (6, 2)],
    6: [(4, 7), (5, 2), (7, 3)],
    7: [(3, 6), (4, 2), (6, 3)]
}

print(dijkstra(G, 1))