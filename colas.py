import os 
os.system("cls")
class NodoCola(object):

    def _init_(self):
        self.sig = None
        self.info = None

class Queue(object):
    def _init_(self): #constructor
        self.frente = None #no contiene nada en ningun tipo de datos
        self.final = None
        self.tamanio = 0

    def _str_(self):
        return f"Tamaño: {self.tamanio}"

    def cola_vacia(self):
        return self.frente is None

    def obtener_tamanio(self):
        return self.tamanio

    def en_colar(self, dato):
        nodo = NodoCola()   
        nodo.info = dato
        nodo.sig = None
        if self.cola_vacia():
            self.frente = nodo
            self.final = nodo
        else:
            self.final.sig = nodo
            self.final = nodo
        self.tamanio += 1

    def desencolar(self):
        if self.cola_vacia():
            return None 
        x = self.frente.info
        self.frente = self.frente.sig
        self.tamanio -=1
        if self.frente is None:
            self.final = None
        return x

    def buscar(self, dato):
        actual = self.frente
        posicion = 1
        while actual is not None:
            if actual.info == dato:
                return posicion
            actual = actual.sig
            posicion += 1
        return -1

    def limpiar(self):
        self.frente = None
        self.final = None
        self.tamanio = 0