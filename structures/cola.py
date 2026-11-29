
class Cola:

    def __init__(self):
        self.__elementos = []
        self.__frente = 0

    def encolar(self, elemento):
        self.__elementos.append(elemento)

    def desencolar(self):
        if self.esta_vacia():
            return None

        elemento = self.__elementos[self.__frente]
        self.__frente += 1

        if self.__frente == len(self.__elementos):
            self.__elementos = []
            self.__frente = 0

        return elemento

    def frente(self):
        if self.esta_vacia():
            return None
        return self.__elementos[self.__frente]

    def esta_vacia(self):
        return self.__frente >= len(self.__elementos)

    def cantidad(self):
        return len(self.__elementos) - self.__frente
