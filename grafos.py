import os
from matplotlib import plt 
os.system("cls")
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre  
        self.conexiones = []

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
        nodo_origen.conexiones.append((nodo_destino, nodo_origen))
        nodo_destino.conexiones.append((nodo_origen, nodo_destino))

    def conxecciones(self):
        for nombre, nodo in self.nodos.items():
            for vecino, distancia in nodo.conxecciones:
                if nombre < vecino.nombre:
                    print(f"""
{nombre} - {vecino.nombre} 
distancia: {distancia} km""")

    def dijkstra(self, inicio, final):
        if inicio not in self.nodos or final not in self.nodos:
            return None, None
        distancia = {}
        anteriores = {}
        pendientes = {}

