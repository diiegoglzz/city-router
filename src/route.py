import sys, os
sys.path.insert(0, os.path.dirname(__file__))

import osmnx as ox
from dijkstra import dijkstra

def encontrar_nodo_mas_cercano(G, lat, lon):
    return ox.distance.nearest_nodes(G, X=lon, Y=lat)

def calcular_ruta(G, origen_nodo, destino_nodo):
    dist, camino = dijkstra(G, origen_nodo, destino_nodo)
    return dist, camino

if __name__ == "__main__":
    G = ox.load_graphml("data/mieres_drive.graphml")

    # Diagnóstico: extensión real del grafo
    nodos_data = list(G.nodes(data=True))
    xs = [d["x"] for _, d in nodos_data]
    ys = [d["y"] for _, d in nodos_data]
    print("Lon min/max:", min(xs), max(xs))
    print("Lat min/max:", min(ys), max(ys))
    print("Nodos:", len(nodos_data))

    # Tomamos dos nodos reales del grafo, bien separados
    nodos = list(G.nodes())
    origen_nodo = nodos[0]
    destino_nodo = nodos[len(nodos) // 2]

    origen = (G.nodes[origen_nodo]["y"], G.nodes[origen_nodo]["x"])
    destino = (G.nodes[destino_nodo]["y"], G.nodes[destino_nodo]["x"])

    print("\nOrigen:", origen, "-> nodo", origen_nodo)
    print("Destino:", destino, "-> nodo", destino_nodo)

    # Comprobar que nearest_nodes devuelve los nodos correctos
    o2 = encontrar_nodo_mas_cercano(G, *origen)
    d2 = encontrar_nodo_mas_cercano(G, *destino)
    print("nearest_nodes origen:", o2, "coincide:", o2 == origen_nodo)
    print("nearest_nodes destino:", d2, "coincide:", d2 == destino_nodo)

    # Calcular ruta
    dist, camino = calcular_ruta(G, origen_nodo, destino_nodo)
    print(f"\nDistancia: {dist:.2f} m")
    print(f"Nodos en la ruta: {len(camino)}")
    print(f"Primer nodo: {camino[0]}, último: {camino[-1]}")