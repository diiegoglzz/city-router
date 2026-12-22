import osmnx as ox

# Descargar la red vial de mieres (solo calles transitables en coche)
G = ox.graph_from_point((43.25, -5.77), dist=3000, network_type="drive")

print("Nodos: ", G.number_of_nodes())
print("Aristas: ", G.number_of_edges())
print("Dirigido: ", G.is_directed())
print("Multigrafo: ", G.is_multigraph())

# Guardar para no volver a descargar cada vez
ox.save_graphml(G, "data/mieres_drive.graphml")
print("Guardado en data/mieres_drive.graphml")