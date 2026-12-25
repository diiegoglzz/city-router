# city-router

Calculador de rutas más cortas sobre la red vial real de Mieres (Asturias), usando datos de OpenStreetMap.

## Qué hace

- Descarga la red vial de Mieres desde OpenStreetMap (633 nodos, 1331 aristas).
- Modela intersecciones como nodos y calles como aristas de un grafo dirigido y multigrafo.
- Implementa Dijkstra desde cero (sin usar NetworkX para el cálculo).
- Valida el resultado contra NetworkX en 10 pares aleatorios de nodos.
- Dibuja la ruta más corta sobre el mapa.

## Stack

- Python 3.13
- OSMnx (descarga y modelado del grafo)
- NetworkX (solo para validación)
- Matplotlib (visualización)

## Cómo ejecutarlo

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts\download_graph.py
python src\dijkstra.py
python src\visualize.py