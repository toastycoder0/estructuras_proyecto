class Entregas:
    def __init__(self, grafo):
        self.grafo = grafo

    def asignar_pedidos(self, pedidos):
        ciudad = pedidos["ciudad"]
        if ciudad not in self.grafo.nodos:
            return f"La ciudad {ciudad} no existe en el grafo."
        nodo = self.grafo.nodos[ciudad]
        nodo.pedidos.append(pedidos)
        return f"Pedido asignado a la ciudad {ciudad}."

    def entregas(self, id, origen):
        for nombre, nodo in self.grafo.nodos.items():
            for pedido in nombre.pedidos:
                if pedido["id"] == id :
                    ruta, distancia = self.grafo.dijkstra(origen, nombre)
                    if ruta is None:
                        return f"No se encontró una ruta desde {origen} hasta {nombre}."
                    pedido["estado"] = "entregado"
                    nodo.pedidos.remove(pedido)
                    return (
                        f"Pedido entregado desde {origen} "
                        f"hasta {nombre}. "
                        f"Ruta: {' -> '.join(ruta)}. "
                        f"Distancia: {distancia} km."
                    )
                return f"No se encontró el pedido {id}."