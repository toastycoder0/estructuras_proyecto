from estructuras.grafos import Grafo
from pedidos import Pedidos

# Red de 6 centros con sus rutas (origen, destino, distancia en km)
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


# Grafo con los centros y sus rutas
grafo = Grafo()

for nombre in CENTROS:
    grafo.agregar_centro(nombre)
for origen, destino, distancia in RUTAS:
    grafo.agregar_ruta(origen, destino, distancia)

# Sistema que maneja la cola, los arboles y el historial
sistema = Pedidos(grafo)

# 1) Crear pedido: queda en la cola como pendiente
pedido = sistema.crear_pedido("Carlos", "Centro A", "Centro C")
print("1) Pedido creado:", pedido)
print("   Pendientes:", sistema.listar_pendientes())

# 2) Procesar: sale de la cola, se inserta en el arbol del origen
#    y se calcula la ruta mas corta con Dijkstra
resultado = sistema.procesar_pedido()
print("2) Procesado ->", resultado["pedido"]["estatus"])
print("   Ruta optima:", resultado["ruta"], "=", resultado["distancia"], "km")
print("   Arbol del origen:", grafo.nodos["Centro A"].arbol.inorden())

# 3) Mover al destino: sale del arbol del origen, entra al del destino
sistema.mover_pedido(pedido["id"])
print("3) En destino ->", pedido["estatus"])
print("   Arbol del destino:", grafo.nodos["Centro C"].arbol.inorden())

# 4) Completar: sale del arbol del destino y pasa al historial (pila)
sistema.completar_pedido(pedido)
print("4) Completado ->", pedido["estatus"])
print("   Historial (Pila):", sistema.historial.listar())
