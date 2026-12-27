import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import osmnx as ox
from flask import Flask, request, jsonify, send_from_directory
from dijkstra import dijkstra

app = Flask(__name__, static_folder="static")

G = ox.load_graphml("data/mieres_drive.graphml")

def nearest(lat, lon):
    return ox.distance.nearest_nodes(G, X=lon, Y=lat)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/ruta", methods=["POST"])
def ruta():
    data = request.get_json()
    origen = data["origen"]
    destino = data["destino"]

    o_nodo = nearest(origen[0], origen[1])
    d_nodo = nearest(destino[0], destino[1])

    if o_nodo == d_nodo:
        return jsonify({"error": "origen y destino son el mismo nodo"}), 400

    dist, camino = dijkstra(G, o_nodo, d_nodo)

    if not camino:
        return jsonify({"error": "no hay ruta entre esos puntos"}), 404

    coords = [[G.nodes[n]["y"], G.nodes[n]["x"]] for n in camino]

    return jsonify({
        "distancia": dist,
        "camino": coords,
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)