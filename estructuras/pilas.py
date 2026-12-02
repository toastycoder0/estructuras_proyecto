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

    def apilar(self, dato):
        nodo = NodoPila(dato)
        nodo.sig = self.cima
        self.cima = nodo
        self.tamanio += 1

    def listar(self):
        elementos = []
        actual = self.cima
        while actual is not None:
            elementos.append(actual.info)
            actual = actual.sig
        return elementos
