from estructuras.arboles import ArbolBinario


class NodoGrafo:

    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []
        self.arbol = ArbolBinario()


class Grafo:

    def __init__(self):
        self.nodos = {}

    def agregar_centro(self, nombre):
        if nombre not in self.nodos:
            self.nodos[nombre] = NodoGrafo(nombre)

    def agregar_ruta(self, origen, destino, distancia):
        self.agregar_centro(origen)
        self.agregar_centro(destino)
        nodo_origen = self.nodos[origen]
        nodo_destino = self.nodos[destino]
        nodo_origen.conexiones.append((nodo_destino, distancia))
        nodo_destino.conexiones.append((nodo_origen, distancia))

    def listar_rutas(self):
        rutas = []
        for nombre, nodo in self.nodos.items():
            for vecino, distancia in nodo.conexiones:
                if nombre < vecino.nombre:
                    rutas.append(
                        f"{nombre} - {vecino.nombre}: {distancia} km"
                    )
        return rutas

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
