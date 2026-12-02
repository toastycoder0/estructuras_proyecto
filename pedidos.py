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

    def buscar_por_id(self, pedido_id):
        for nodo in self.grafo.nodos.values():
            arbol = nodo.arbol
            for dato in self.pedidos_de(arbol):
                if dato["id"] == pedido_id:
                    return dato
        return None

    def nodo_con_pedido(self, pedido_id):
        for nombre, nodo in self.grafo.nodos.items():
            for dato in self.pedidos_de(nodo.arbol):
                if dato["id"] == pedido_id:
                    return nombre
        return None

    def pedidos_de(self, arbol):
        resultado = []
        self.recolectar(arbol.raiz, resultado)
        return resultado

    def recolectar(self, nodo, resultado):
        if nodo is not None:
            self.recolectar(nodo.izquierdo, resultado)
            resultado.append(nodo.dato)
            self.recolectar(nodo.derecho, resultado)

    def mover_pedido(self, pedido_id):
        nodo_actual = self.nodo_con_pedido(pedido_id)
        if nodo_actual is None:
            return None
        pedido = self.buscar_por_id(pedido_id)
        self.grafo.nodos[nodo_actual].arbol.eliminar(pedido_id)
        ruta, distancia = self.grafo.dijkstra(
            pedido["origen"], pedido["destino"]
        )
        self.grafo.nodos[pedido["destino"]].arbol.insertar(pedido)
        pedido["estatus"] = "Listo en Destino"
        pedido["nodo_actual"] = pedido["destino"]
        return {"pedido": pedido, "ruta": ruta, "distancia": distancia}

    def pedidos_en_nodo(self, nombre):
        nodo = self.grafo.nodos.get(nombre)
        if nodo is None:
            return []
        return self.pedidos_de(nodo.arbol)
