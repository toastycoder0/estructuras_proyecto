import os
import matplotlib.pyplot as plt
import networkx as nx
from colas import Queue
os.system("cls")


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierdo = None
        self.derecho = None
        self.cola = Queue()



class ArbolBinario:
    def __init__(self):
        self.raiz = Nodo(2)
        self.raiz.izquierdo = Nodo(1)
        self.raiz.derecho = Nodo(3)

    def insertar(self, dato):
        nuevo = Nodo(dato)
        if self.raiz is None:
            self.raiz = nuevo
        else:
            self._insertar_recursivo(self.raiz, nuevo)

    def _insertar_recursivo(self, actual, nuevo):
        if nuevo.dato < actual.dato:
            if actual.izquierdo is None:
                actual.izquierdo = nuevo
            else:
                self._insertar_recursivo(actual.izquierdo, nuevo)
        else:
            if actual.derecho is None:
                actual.derecho = nuevo
            else:
                self._insertar_recursivo(actual.derecho, nuevo)

    def obtener_hojas(self, nodo, hojas=None):
        if hojas is None:
            hojas = []
        if nodo is not None:
            if nodo.izquierdo is None and nodo.derecho is None:
                hojas.append(nodo.dato)
            self.obtener_hojas(nodo.izquierdo, hojas)
            self.obtener_hojas(nodo.derecho, hojas)
        return hojas

    def nodo_internos(self, nodo, internos=None):
        if internos is None:
            internos = []
        if nodo is not None:
            if nodo.izquierdo is not None or nodo.derecho is not None:
                internos.append(nodo.dato)
            self.nodo_internos(nodo.izquierdo, internos)
            self.nodo_internos(nodo.derecho, internos)
        return internos

    def agregar_nodos(self, nodo, grafo):
        if nodo is not None:
            grafo.add_node(nodo.dato)

            if nodo.izquierdo is not None:
                grafo.add_edge(nodo.dato, nodo.izquierdo.dato)
                self.agregar_nodos(nodo.izquierdo, grafo)

            if nodo.derecho is not None:
                grafo.add_edge(nodo.dato, nodo.derecho.dato)
                self.agregar_nodos(nodo.derecho, grafo)

    def agregar_pedidos(self,id, prioridad):
        if prioridad == 1:
            self.raiz.cola.en_colar(id)
        elif prioridad == 2:
            self.raiz.izquierdo.cola.en_colar(id)
        elif prioridad == 3:
            self.raiz.derecho.cola.en_colar(id)
        else:
            return False
        return True
    
    def obtener_pedidos(self):
        if not self.raiz.izquierdo.cola.cola_vacia():
            return self.raiz.izquierdo.cola.desencolar()

        elif not self.raiz.cola.cola_vacia():
            return self.raiz.cola.desencolar()

        elif not self.raiz.derecho.cola.cola_vacia():
            return self.raiz.derecho.cola.desencolar()
        return None


prioridades = [2, 1, 3]
