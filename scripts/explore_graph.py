import osmnx as ox 

G = ox.load_graphml("data/mieres_drive.graphml")

print("Nodos: ", G.number_of_nodes())
print("Aristas: ", G.number_of_edges())
print("Dirigido: ", G.is_directed())
print("Multigrafo: ", G.is_multigraph())

nodos = list(G.nodes(data=True))
print("\nEjemplo de nodo: ", nodos[0])

aristas = list(G.edges(data=True))
print("\nEjemplo de arista: ", aristas[0])


u = nodos[0][0]
print(f"\nAristas salientes de {u}: ")
for e in list(G.edges(u, data=True))[:3]:
    print(" ", e)