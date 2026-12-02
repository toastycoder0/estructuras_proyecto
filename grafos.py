from arboles import ArbolBinario
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []
        self.pedidos = []
        self.arbol = ArbolBinario()


class Grafo:
    def __init__(self):
        self.nodos = {}

    def nodo(self, nombre):
        if nombre not in self.nodos:
            self.nodos[nombre] = Nodo(nombre)

    def aristas(self, origen, destino, distancia):
        self.nodo(origen)
        self.nodo(destino)
        nodo_origen = self.nodos[origen]
        nodo_destino = self.nodos[destino]
        nodo_origen.conexiones.append((nodo_destino, distancia))
        nodo_destino.conexiones.append((nodo_origen, distancia))

    def conexiones(self):
        resultado = ""
        for nombre, nodo in self.nodos.items():
            for vecino, distancia in nodo.conexiones:
                if nombre < vecino.nombre:
                    resultado += f"""
{nombre} - {vecino.nombre}
Distancia: {distancia} km
"""
        return resultado

    def dijkstra(self, inicio, final):
        if inicio not in self.nodos or final not in self.nodos:
            return None, None
        distancia = {}
        anteriores = {}
        pendientes = []
        for nombre in self.nodos:
            distancia[nombre] = float("inf")
        distancia[inicio] = 0
        pendientes.append(inicio)
        while pendientes:
            actual = min(pendientes, key=lambda x: distancia[x])
            pendientes.remove(actual)

            if actual == final:
                break

            nodo_actual = self.nodos[actual]

            for vecino, peso in nodo_actual.conexiones:

                nueva_distancia = distancia[actual] + peso

                if nueva_distancia < distancia[vecino.nombre]:

                    distancia[vecino.nombre] = nueva_distancia
                    anteriores[vecino.nombre] = actual

                    if vecino.nombre not in pendientes:
                        pendientes.append(vecino.nombre)

        if distancia[final] == float("inf"):
            return None, None

        ruta = []
        actual = final

        while actual != inicio:
            ruta.append(actual)
            actual = anteriores[actual]

        ruta.append(inicio)
        ruta.reverse()

        return ruta, distancia[final]
ciudades = ["Veracruz", "Puebla", "Coatzacoalcos"]
