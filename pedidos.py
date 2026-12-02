import json
from datetime import datetime
from arboles import ArbolBinario


class Pedidos:
    def __init__(self):
        with open("diccionarios.json", "r", encoding="utf-8") as archivo:
            self.lista_pedidos = json.load(archivo)
        self.arbol = ArbolBinario()

    def crear_pedido(self, ciudad, prioridad):
        pedido = {
            "id": "HG999",
            "estado": "creado",
            "ciudad": ciudad,
            "prioridad": prioridad,
            "creacion": datetime.now().strftime("%d/%m/%Y")
        }
        self.lista_pedidos.append(pedido)
        return "pedido agregado con exito"

    def eliminar_pedido(self, id):
        for pedido in self.lista_pedidos:
            if pedido["id"] == id:
                self.lista_pedidos.remove(pedido)
                return "pedido borrado con exito"
        return "Pedido no encontrado"

    def enviar_a_arbol(self, id):
        for pedido in self.lista_pedidos:
            if pedido["id"] == id:
                if pedido["estado"] == "en arbol":
                    return "El pedido ya está en el árbol"
                self.arbol.insertar((pedido["prioridad"], pedido["id"]))
                pedido["estado"] = "en arbol"
                return pedido
        return None
