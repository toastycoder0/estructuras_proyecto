class NodoArbol:

    def __init__(self, dato):
        self.dato = dato
        self.izquierdo = None
        self.derecho = None


class ArbolBinario:

    def __init__(self):
        self.raiz = None

    def _clave(self, dato):
        if isinstance(dato, dict):
            return dato["id"]
        return dato

    def insertar(self, dato):
        nuevo = NodoArbol(dato)
        if self.raiz is None:
            self.raiz = nuevo
        else:
            self._insertar(self.raiz, nuevo)

    def _insertar(self, actual, nuevo):
        if self._clave(nuevo.dato) < self._clave(actual.dato):
            if actual.izquierdo is None:
                actual.izquierdo = nuevo
            else:
                self._insertar(actual.izquierdo, nuevo)
        else:
            if actual.derecho is None:
                actual.derecho = nuevo
            else:
                self._insertar(actual.derecho, nuevo)

    def existe(self, dato):
        clave = self._clave(dato)
        actual = self.raiz
        while actual is not None:
            if clave == self._clave(actual.dato):
                return True
            if clave < self._clave(actual.dato):
                actual = actual.izquierdo
            else:
                actual = actual.derecho
        return False

    def buscar(self, dato):
        if self.existe(dato):
            return f"El dato {dato} sí está en el árbol"
        return f"El dato {dato} no está en el árbol"

    def eliminar(self, dato):
        if not self.existe(dato):
            return f"No se pudo eliminar: {dato} no está en el árbol"
        self.raiz = self._eliminar(self.raiz, dato)
        return f"El dato {dato} se eliminó con éxito"

    def _eliminar(self, nodo, dato):
        if nodo is None:
            return None
        if self._clave(dato) < self._clave(nodo.dato):
            nodo.izquierdo = self._eliminar(nodo.izquierdo, dato)
            return nodo
        if self._clave(dato) > self._clave(nodo.dato):
            nodo.derecho = self._eliminar(nodo.derecho, dato)
            return nodo
        if nodo.izquierdo is None and nodo.derecho is None:
            return None
        if nodo.izquierdo is None:
            return nodo.derecho
        if nodo.derecho is None:
            return nodo.izquierdo
        sucesor = self._minimo(nodo.derecho)
        nodo.dato = sucesor.dato
        nodo.derecho = self._eliminar(nodo.derecho, sucesor.dato)
        return nodo

    def _minimo(self, nodo):
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo

    def inorden(self):
        return self._inorden(self.raiz, [])

    def _inorden(self, nodo, claves):
        if nodo is not None:
            self._inorden(nodo.izquierdo, claves)
            claves.append(self._clave(nodo.dato))
            self._inorden(nodo.derecho, claves)
        return claves

    def preorden(self):
        return self._preorden(self.raiz, [])

    def _preorden(self, nodo, claves):
        if nodo is not None:
            claves.append(self._clave(nodo.dato))
            self._preorden(nodo.izquierdo, claves)
            self._preorden(nodo.derecho, claves)
        return claves

    def postorden(self):
        return self._postorden(self.raiz, [])

    def _postorden(self, nodo, claves):
        if nodo is not None:
            self._postorden(nodo.izquierdo, claves)
            self._postorden(nodo.derecho, claves)
            claves.append(self._clave(nodo.dato))
        return claves

    def cargar_en_grafo(self, grafo, nodo=None):
        if nodo is None:
            nodo = self.raiz
        if nodo is not None:
            grafo.add_node(self._clave(nodo.dato))
            if nodo.izquierdo is not None:
                grafo.add_edge(
                    self._clave(nodo.dato),
                    self._clave(nodo.izquierdo.dato)
                )
                self.cargar_en_grafo(grafo, nodo.izquierdo)
            if nodo.derecho is not None:
                grafo.add_edge(
                    self._clave(nodo.dato),
                    self._clave(nodo.derecho.dato)
                )
                self.cargar_en_grafo(grafo, nodo.derecho)
