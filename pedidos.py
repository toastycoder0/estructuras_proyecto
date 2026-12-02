from estructuras.colas import Cola
from estructuras.pilas import Pila


class Pedidos:

    def __init__(self, grafo):
        self.grafo = grafo
        self.lista_pedidos = []
        self.cola_recepcion = Cola()
        self.historial = Pila()
        self.siguiente_id = 1

    def crear_pedido(self, remitente, origen, destino):
        if origen not in self.grafo.nodos:
            return None
        if destino not in self.grafo.nodos:
            return None
        pedido = {
            "id": self.siguiente_id,
            "remitente": remitente,
            "origen": origen,
            "destino": destino,
            "estatus": "Recibido",
        }
        self.siguiente_id += 1
        self.lista_pedidos.append(pedido)
        self.cola_recepcion.en_colar(pedido)
        return pedido

    def listar_pendientes(self):
        return self.cola_recepcion.listar()

    def procesar_pedido(self):
        if self.cola_recepcion.cola_vacia():
            return None
        pedido = self.cola_recepcion.desencolar()
        ruta, distancia = self.grafo.dijkstra(
            pedido["origen"], pedido["destino"]
        )
        self.grafo.nodos[pedido["origen"]].arbol.insertar(pedido)
        pedido["estatus"] = "En Bodega Origen"
        return {"pedido": pedido, "ruta": ruta, "distancia": distancia}

    def iniciar_trayecto(self, pedido):
        self.grafo.nodos[pedido["origen"]].arbol.eliminar(pedido["id"])
        pedido["estatus"] = "En Camino"
        return pedido

    def recibir_en_destino(self, pedido):
        self.grafo.nodos[pedido["destino"]].arbol.insertar(pedido)
        pedido["estatus"] = "Listo en Destino"
        return pedido

    def completar_pedido(self, pedido):
        self.grafo.nodos[pedido["destino"]].arbol.eliminar(pedido["id"])
        pedido["estatus"] = "Entregado"
        self.historial.apilar(pedido)
        return pedido
