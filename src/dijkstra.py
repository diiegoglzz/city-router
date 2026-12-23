import heapq
import osmnx as ox

def dijkstra(G, source, target):
    # dist: mejor distancia conocida a cada nodo
    dist = {source: 0.0}
    # prev: nodo anterior en el mejor camino
    prev = {}
    # cola de prioridad: (distancia, nodo)
    pq = [(0.0, source)]

    while pq:
        # Sacamos el nodo con menor distancia
        d_actual, u = heapq.heappop(pq)

        # Si ya tenemos una distancia mejor para u, ignoramos esta entrada
        # (puede haber entradas duplicadas en la cola)
        if d_actual > dist.get(u, float("inf")):
            continue

        # Si llegamos al destino, podemos parar
        if u == target:
            break

        # Exploramos todas las aristas salientes de u
        # OJO: es multigrafo, así que G.edges(u, data=True) devuelve
        # tuplas (u, v, key, data) de 4 elementos
        for u, v, key, data in G.edges(u, data=True, keys=True):
            peso = data["length"]
            nueva_dist = d_actual + peso

            # Si encontramos un camino mejor a v, lo actualizamos
            if nueva_dist < dist.get(v, float("inf")):
                dist[v] = nueva_dist
                prev[v] = u
                heapq.heappush(pq, (nueva_dist, v))

    # Si target no está en dist, no hay camino
    if target not in dist:
        return float("inf"), []

    # Reconstruir el camino desde target hacia atrás
    camino = []
    actual = target
    while actual != source:
        camino.append(actual)
        actual = prev[actual]
    camino.append(source)
    camino.reverse()  # invertir para que vaya de source a target

    return dist[target], camino

if __name__ == "__main__":
    import networkx as nx

    G = ox.load_graphml("data/mieres_drive.graphml")
    nodos = list(G.nodes())

    # Prueba con varios pares
    for i in range(10):
        origen = nodos[i * 50]
        destino = nodos[-1 - i * 50]
        dist, camino = dijkstra(G, origen, destino)
        dist_nx = nx.shortest_path_length(G, origen, destino, weight="length")
        print(f"Par {i}: dijkstra={dist:.2f}  nx={dist_nx:.2f}  coinciden={abs(dist - dist_nx) < 1e-6}")