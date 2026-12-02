class NodoPila:

    def __init__(self, dato):
        self.info = dato
        self.sig = None


class Pila:

    def __init__(self):
        self.cima = None
        self.tamanio = 0

    def __str__(self):
        return f"Pila de {self.tamanio} elemento(s)"

    def pila_vacia(self):
        return self.cima is None

    def obtener_tamanio(self):
        return self.tamanio

    def apilar(self, dato):
        nodo = NodoPila(dato)
        nodo.sig = self.cima
        self.cima = nodo
        self.tamanio += 1

    def desapilar(self):
        if self.pila_vacia():
            return None
        dato = self.cima.info
        self.cima = self.cima.sig
        self.tamanio -= 1
        return dato

    def en_cima(self):
        if self.pila_vacia():
            return None
        return self.cima.info

    def buscar(self, dato):
        actual = self.cima
        posicion = 1
        while actual is not None:
            if actual.info == dato:
                return posicion
            actual = actual.sig
            posicion += 1
        return -1

    def listar(self):
        elementos = []
        actual = self.cima
        while actual is not None:
            elementos.append(actual.info)
            actual = actual.sig
        return elementos

    def limpiar(self):
        self.cima = None
        self.tamanio = 0
