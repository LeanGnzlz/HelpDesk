
class NodoBST:

    def __init__(self, clave, elemento):
        self.clave = clave
        self.elemento = elemento
        self.izquierda = None
        self.derecha = None


class ArbolBinario:

    def __init__(self):
        self.raiz = None

    def insertar(self, clave, elemento):
        if self.raiz is None:
            self.raiz = NodoBST(clave, elemento)
            return True

        return self._insertar(self.raiz, clave, elemento)

    def _insertar(self, nodo, clave, elemento):
        if clave == nodo.clave:
            return False

        if clave < nodo.clave:
            if nodo.izquierda is None:
                nodo.izquierda = NodoBST(clave, elemento)
                return True

            return self._insertar(nodo.izquierda, clave, elemento)

        if nodo.derecha is None:
            nodo.derecha = NodoBST(clave, elemento)
            return True

        return self._insertar(nodo.derecha, clave, elemento)

    def buscar(self, clave):
        comparaciones = 0
        actual = self.raiz

        while actual is not None:
            comparaciones += 1

            if clave == actual.clave:
                return actual.elemento, comparaciones

            if clave < actual.clave:
                actual = actual.izquierda
            else:
                actual = actual.derecha

        return None, comparaciones

    def inorden(self):
        resultado = []
        self._inorden(self.raiz, resultado)
        return resultado

    def _inorden(self, nodo, resultado):
        if nodo is not None:
            self._inorden(nodo.izquierda, resultado)
            resultado.append(nodo.elemento)
            self._inorden(nodo.derecha, resultado)
