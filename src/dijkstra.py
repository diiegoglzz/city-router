import heapq
import osmnx as ox

def dijkstra(G, source, target):
    """
    Devuelve (distancia_total, camino) donde camino es lista de nodos.
    Si no hay camino, devuelve (inf, []).
    """
    # dist: dict nodo -> mejor distancia conocida
    dist = {source: 0.0}
    # prev: dict nodo -> nodo anterior en el mejor camino
    prev = {}
    # cola de prioridad: (distancia, nodo)
    pq = [(0.0, source)]
    # conjunto de visitados (opcional pero útil para no reprocesar)
    visited = set()

    while pq:
        # 1. saca el nodo con menor distancia de la cola
        # 2. si ya está visitado, sáltalo
        # 3. si es el target, puedes parar (opcional, pero más rápido)
        # 4. marca como visitado
        # 5. para cada arista saliente (u, v, key, data) de este nodo:
        #      peso = data["length"]
        #      nueva_dist = dist_actual + peso
        #      si v no está en dist o nueva_dist < dist[v]:
        #          actualiza dist[v], prev[v], y mete (nueva_dist, v) en la cola
        pass

    # reconstruir camino desde target hacia atrás usando prev
    # si target no está en dist, no hay camino
    return (float("inf"), [])


if __name__ == "__main__":
    G = ox.load_graphml("data/mieres_drive.graphml")
    nodos = list(G.nodes())
    origen = nodos[0]
    destino = nodos[-1]

    distancia, camino = dijkstra(G, origen, destino)
    print("Distancia:", distancia)
    print("Camino (primeros 10 nodos):", camino[:10])