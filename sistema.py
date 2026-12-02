from estructuras.grafos import Grafo
from pedidos import Pedidos
from constantes import sucursales, RUTAS, PAQUETES_INICIALES


def construir_grafo():
    grafo = Grafo()
    for nombre in sucursales:
        grafo.agregar_centro(nombre)
    for origen, destino, distancia in RUTAS:
        grafo.agregar_ruta(origen, destino, distancia)
    return grafo


grafo = construir_grafo()
sistema = Pedidos(grafo)

for paquete in PAQUETES_INICIALES:
    sistema.crear_pedido(
        paquete["remitente"], paquete["origen"], paquete["destino"]
    )
