from estructuras.grafos import Grafo
from pedidos import Pedidos

# La red de distribucion tiene 6 centros. Cada ruta guarda tres valores:
# el centro de origen, el centro de destino y la distancia en kilometros.
CENTROS = ["Centro A", "Centro B", "Centro C",
           "Centro D", "Centro E", "Centro F"]

RUTAS = [
    ("Centro A", "Centro B", 120),
    ("Centro A", "Centro C", 250),
    ("Centro B", "Centro D", 80),
    ("Centro B", "Centro E", 310),
    ("Centro C", "Centro D", 90),
    ("Centro C", "Centro E", 140),
    ("Centro D", "Centro F", 200),
    ("Centro E", "Centro F", 60),
]


# Creamos el grafo vacio, agregamos los centros como nodos y luego las rutas
# como aristas entre nodos. Así queda armada toda la red de transporte.
grafo = Grafo()

for nombre in CENTROS:
    grafo.agregar_centro(nombre)
for origen, destino, distancia in RUTAS:
    grafo.agregar_ruta(origen, destino, distancia)

# El sistema orquesta todo el recorrido de los pedidos:
# usa una cola para los pendientes, un arbol por cada centro (para saber en
# qué nodo está cada pedido) y una pila para el historial de entregados.
sistema = Pedidos(grafo)

# 1) Crear pedido
# El pedido se registra con un id y queda esperando en la cola como pendiente,
# todavía no se mueve a ningun centro.
pedido = sistema.crear_pedido("Carlos", "Centro A", "Centro C")
print("1) Pedido creado:", pedido)
print("   Pendientes:", sistema.listar_pendientes())

# 2) Procesar
# El pedido sale de la cola y queda "en la bodega" del centro de origen.
# Además se calcula la ruta mas corta (Dijkstra) entre origen y destino.
resultado = sistema.procesar_pedido()
print("2) Procesado ->", resultado["pedido"]["estatus"])
print("   Ruta optima:", resultado["ruta"], "=", resultado["distancia"], "km")
print("   Arbol del origen:", grafo.nodos["Centro A"].arbol.inorden())

# 3) Mover al destino
# El pedido sale del arbol del centro de origen y entra al arbol del centro
# de destino. Ahora está esperando ahí para entregarse.
sistema.mover_pedido(pedido["id"])
print("3) En destino ->", pedido["estatus"])
print("   Arbol del destino:", grafo.nodos["Centro C"].arbol.inorden())

# 4) Completar
# El pedido sale del arbol del destino y queda registrado en el historial,
# que se guarda como una pila. El proceso terminó.
sistema.completar_pedido(pedido)
print("4) Completado ->", pedido["estatus"])
print("   Historial (Pila):", sistema.historial.listar())
