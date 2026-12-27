# city-router

Calculador de rutas sobre la red vial real de Mieres (Asturias) usando datos de OpenStreetMap.

## Qué hace

- Descarga la red vial de Mieres desde OpenStreetMap (633 nodos, 1331 aristas).
- Modela intersecciones como nodos y calles como aristas de un grafo dirigido y multigrafo.
- Implementa Dijkstra desde cero (sin usar NetworkX para el cálculo).
- Valida el resultado contra NetworkX en 10 pares aleatorios de nodos.
- Ofrece una app web interactiva: haces clic en el mapa para elegir origen y destino, y la ruta se calcula en tiempo real.

## Stack

- Python 3.13
- OSMnx (descarga y modelado del grafo)
- NetworkX (solo para validación)
- Flask (backend)
- Leaflet (frontend interactivo)
- Matplotlib (visualización estática alternativa)

## Arquitectura
Navegador (HTML + Leaflet)
│ clic en el mapa → lat/lon
│ fetch POST /ruta {origen, destino}
▼
Backend Flask (app.py)
│ grafo cargado en memoria al arrancar
│ ejecuta Dijkstra (src/dijkstra.py)
▼
JSON {distancia, camino}
│
▼
Navegador dibuja la polilínea y los marcadores

## Cómo ejecutarlo

### App web (recomendado)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts\download_graph.py
python app.py
```
abrir http://localhost:5000 en el navegador

## Scripts auxiliares
- python scripts\download_graph.py — descarga el grafo de OSM y lo guarda en data/
- python scripts\explore_graph.py — explora la estructura del grafo
- python src\dijkstra.py — valida Dijkstra contra NetworkX
- python src\visualize.py — visualización estática con Matplotlib (alternativa)

## Estructura
- app.py — servidor Flask y endpoint /ruta
- static/index.html — frontend Leaflet
- scripts/download_graph.py — descarga del grafo desde OSM
- scripts/explore_graph.py — exploración de la estructura del grafo
- src/dijkstra.py — implementación de Dijkstra + validación
- src/route.py — búsqueda de nodos por coordenadas (nearest_nodes)
- src/visualize.py — visualización estática con Matplotlib

## LICENCIA

MIT - ver [LICENSE](LICENSE).

![Captura de la app](docs/screenshot.png)