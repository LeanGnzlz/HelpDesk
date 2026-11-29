
class Pila:

    def __init__(self):
        self.__elementos = []

    def apilar(self, elemento):
        self.__elementos.append(elemento)

    def desapilar(self):
        if self.esta_vacia():
            return None
        return self.__elementos.pop()

    def cima(self):
        if self.esta_vacia():
            return None
        return self.__elementos[-1]

    def esta_vacia(self):
        return len(self.__elementos) == 0

    def cantidad(self):
        return len(self.__elementos)
