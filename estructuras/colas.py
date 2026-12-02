class NodoCola:

    def __init__(self, dato):
        self.info = dato
        self.sig = None


class Cola:

    def __init__(self):
        self.frente = None
        self.final = None
        self.tamanio = 0

    def __str__(self):
        return f"Cola de {self.tamanio} elemento(s)"

    def cola_vacia(self):
        return self.frente is None

    def obtener_tamanio(self):
        return self.tamanio

    def en_colar(self, dato):
        nodo = NodoCola(dato)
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
        dato = self.frente.info
        self.frente = self.frente.sig
        self.tamanio -= 1
        if self.frente is None:
            self.final = None
        return dato

    def ver_frente(self):
        if self.cola_vacia():
            return None
        return self.frente.info

    def buscar(self, dato):
        actual = self.frente
        posicion = 1
        while actual is not None:
            if actual.info == dato:
                return posicion
            actual = actual.sig
            posicion += 1
        return -1

    def listar(self):
        elementos = []
        actual = self.frente
        while actual is not None:
            elementos.append(actual.info)
            actual = actual.sig
        return elementos

    def limpiar(self):
        self.frente = None
        self.final = None
        self.tamanio = 0
