import json
from datetime import datetime
from colas import Queue

class Pedidos:
    def __init__(self, grafo):
        self.grafo = grafo

        with open("diccionarios.json", "r", encoding="utf-8") as archivo:
            self.lista_pedidos = json.load(archivo)
        self.cola_pendientes = Queue()
        # Cargar pedidos que todavía no se han asignado
        for pedido in self.lista_pedidos:
            if pedido["estado"] == "creado":
                self.cola_pendientes.en_colar(pedido)

    def guardar(self):
        with open("diccionarios.json", "w", encoding="utf-8") as archivo:
            json.dump(
                self.lista_pedidos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    def crear_pedido(self, ciudad, prioridad):
        if ciudad not in self.grafo.nodos:
            return "Ciudad no encontrada"

        if prioridad not in [1, 2, 3]:
            return "Prioridad incorrecta"
        contador = 1

        while True:
            id_pedido = f"PED{contador:03}"
            existe = False

            for pedido in self.lista_pedidos:
                if pedido["id"] == id_pedido:
                    existe = True
                    break

            if not existe:
                break
            contador += 1

        pedido = {
            "id": id_pedido,
            "estado": "creado",
            "ciudad": ciudad,
            "prioridad": prioridad,
            "creacion": datetime.now().strftime("%d/%m/%Y")
        }

        self.lista_pedidos.append(pedido)

        # Agregar a la cola general
        self.cola_pendientes.en_colar(pedido)

        self.guardar()

        return pedido

    def enviar_a_arbol(self):

        if self.cola_pendientes.cola_vacia():
            return "No hay pedidos pendientes"

        pedido = self.cola_pendientes.frente.info

        ciudad = pedido["ciudad"]

        # Buscar la ciudad en el grafo
        nodo_ciudad = self.grafo.nodos[ciudad]

        # Sacar el pedido de la cola general
        pedido = self.cola_pendientes.desencolar()

        # Agregarlo al árbol de la ciudad
        resultado = nodo_ciudad.arbol.agregar_pedidos(
            pedido,
            pedido["prioridad"]
        )

        if resultado:
            pedido["estado"] = "en arbol"
            self.guardar()
            return pedido

        return "No se pudo asignar el pedido"

    def entregar_pedido(self, ciudad):

        if ciudad not in self.grafo.nodos:
            return "Ciudad no encontrada"

        nodo_ciudad = self.grafo.nodos[ciudad]

        # Sacar el pedido de la cola del árbol
        pedido = nodo_ciudad.arbol.obtener_pedidos()

        if pedido is None:
            return "No hay pedidos para entregar"

        pedido["estado"] = "entregado"

        self.guardar()

        return pedido
