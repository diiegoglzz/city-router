from dijkstra import dijkstra
import osmnx as ox
import matplotlib.pyplot as plt
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

G = ox.load_graphml("data/mieres_drive.graphml")
nodos = list(G.nodes())
origen = nodos[0]
destino = nodos[-1]

dist, camino = dijkstra(G, origen, destino)
print(f"Distancia: {dist: .2f} m")

# Dibujar el grafo en gris y la ruta en rojo
fig, ax = ox.plot_graph_route(
    G,
    camino,
    route_color="r",
    route_linewidth=3,
    node_size=0,
    bgcolor="w",
    show=False,
    close=False,
)
plt.show()