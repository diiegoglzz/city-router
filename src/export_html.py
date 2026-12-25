import sys, os
sys.path.insert(0, os.path.dirname(__file__))

import osmnx as ox
import json
from dijkstra import dijkstra

def ruta_a_geojson(G, camino):
    coords = []
    for node in camino:
        coords.append([G.nodes[node]["x"], G.nodes[node]["y"]])
    return coords


def generar_html(G, camino, origen_nodo, destino_nodo, salida="data/ruta.html"):
    coords = ruta_a_geojson(G, camino)
    origen = [G.nodes[origen_nodo]["x"], G.nodes[origen_nodo]["y"]]
    destino = [G.nodes[destino_nodo]["x"], G.nodes[destino_nodo]["y"]]

    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Ruta Mieres</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <style>
        #map {{ height: 100vh; width: 100%; }}
    </style>
</head>
<body>
    <div id="map"></div>
    <script>
        var map = L.map('map').setView([{origen[1]}, {origen[0]}], 15);
        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
            attribution: '© OpenStreetMap'
        }}).addTo(map);

        var ruta = {json.dumps(coords)};
        var polyline = L.polyline(ruta.map(c => [c[1], c[0]]), {{
            color: 'red', weight: 4
        }}).addTo(map);

        L.marker([{origen[1]}, {origen[0]}]).addTo(map).bindPopup('Origen');
        L.marker([{destino[1]}, {destino[0]}]).addTo(map).bindPopup('Destino');

        map.fitBounds(polyline.getBounds());
    </script>
</body>
</html>"""

    with open(salida, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML generado en {salida}")

if __name__ == "__main__":
    G = ox.load_graphml("data/mieres_drive.graphml")
    nodos = list(G.nodes())
    origen_nodo = nodos[0]
    destino_nodo = nodos[len(nodos) // 2]

    dist, camino = dijkstra(G, origen_nodo, destino_nodo)
    print(f"Distancia: {dist:.2f} m")
    generar_html(G, camino, origen_nodo, destino_nodo)