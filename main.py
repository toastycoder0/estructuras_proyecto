from estructuras.grafos import Grafo
from pedidos import Pedidos

CENTROS = [
    "Centro A",
    "Centro B",
    "Centro C",
    "Centro D",
    "Centro E",
    "Centro F",
]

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


def construir_grafo():
    grafo = Grafo()
    for nombre in CENTROS:
        grafo.agregar_centro(nombre)
    for origen, destino, distancia in RUTAS:
        grafo.agregar_ruta(origen, destino, distancia)
    return grafo


def encabezado(paso, titulo):
    print(f"\n{paso}) {titulo}")


def describir_cantidad(cantidad, palabra):
    sufijo = "" if cantidad == 1 else "s"
    return f"{cantidad} {palabra}{sufijo}"


def describir_pedido(pedido):
    return (
        f"id={pedido['id']}, {pedido['remitente']}, "
        f"{pedido['origen']} -> {pedido['destino']}, {pedido['estatus']}"
    )


def describir_cola(sistema):
    pendientes = len(sistema.listar_pendientes())
    return f"cola: {describir_cantidad(pendientes, 'pendiente')}"


def mostrar_arbol(grafo, nombre_centro):
    arbol = grafo.nodos[nombre_centro].arbol
    print(
        f"arbol {nombre_centro}: inorden {arbol.inorden()} | "
        f"preorden {arbol.preorden()} | postorden {arbol.postorden()}"
    )


def main():
    grafo = construir_grafo()
    print(
        f"Red de distribución: {len(grafo.nodos)} centros, "
        f"{len(RUTAS)} rutas"
    )
    for ruta in grafo.listar_rutas():
        print(ruta)

    sistema = Pedidos(grafo)

    encabezado(1, "Registro")
    pedido = sistema.crear_pedido("Carlos", "Centro A", "Centro C")
    print(f"pedido {describir_pedido(pedido)}")
    print(describir_cola(sistema))

    encabezado(2, "Procesar")
    resultado = sistema.procesar_pedido()
    pedido = resultado["pedido"]
    ruta = " -> ".join(resultado["ruta"])
    print(f"ruta: {ruta}, {resultado['distancia']} km")
    print(f"estatus: {pedido['estatus']}")
    print(describir_cola(sistema))
    arbol_origen = grafo.nodos[pedido["origen"]].arbol
    print(f"buscar: {arbol_origen.buscar(pedido['id'])}")
    mostrar_arbol(grafo, pedido["origen"])

    encabezado(3, "Trayecto")
    sistema.iniciar_trayecto(pedido)
    print(f"salida de {pedido['origen']}: {pedido['estatus']}")
    mostrar_arbol(grafo, pedido["origen"])
    sistema.recibir_en_destino(pedido)
    print(f"llegada a {pedido['destino']}: {pedido['estatus']}")
    mostrar_arbol(grafo, pedido["destino"])

    encabezado(4, "Completado")
    sistema.completar_pedido(pedido)
    print(f"entrega en {pedido['destino']}: {pedido['estatus']}")
    mostrar_arbol(grafo, pedido["destino"])
    historial = sistema.historial.listar()
    descripciones = [describir_pedido(p) for p in historial]
    print(f"historial: {' | '.join(descripciones)}")
    print(f"cima: {describir_pedido(sistema.historial.en_cima())}")
    tamanio = sistema.historial.obtener_tamanio()
    print(f"pila: {describir_cantidad(tamanio, 'elemento')}")


if __name__ == "__main__":
    main()
