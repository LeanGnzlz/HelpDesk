
class NodoCategoria:

    def __init__(self, nombre):
        self.nombre = nombre
        self.subcategorias = []
        self.elementos = []

    def agregar_subcategoria(self, nodo):
        self.subcategorias.append(nodo)

    def agregar_elemento(self, elemento):
        self.elementos.append(elemento)


class ArbolCategorias:

    def __init__(self):
        self.raiz = NodoCategoria("Soporte Técnico")

    def agregar_categoria(self, ruta):
        actual = self.raiz

        for nombre in ruta:
            encontrada = None

            for subcategoria in actual.subcategorias:
                if subcategoria.nombre == nombre:
                    encontrada = subcategoria
                    break

            if encontrada is None:
                encontrada = NodoCategoria(nombre)
                actual.agregar_subcategoria(encontrada)

            actual = encontrada

        return actual

    def buscar_categoria(self, ruta):
        actual = self.raiz

        for nombre in ruta:
            encontrada = None

            for subcategoria in actual.subcategorias:
                if subcategoria.nombre == nombre:
                    encontrada = subcategoria
                    break

            if encontrada is None:
                return None

            actual = encontrada

        return actual

    def agregar_ticket(self, ruta, ticket):
        categoria = self.buscar_categoria(ruta)

        if categoria is None:
            return False

        categoria.agregar_elemento(ticket)
        return True

    def mostrar(self, nodo=None, nivel=0):
        if nodo is None:
            nodo = self.raiz

        print("   " * nivel + "- " + nodo.nombre)

        for elemento in nodo.elementos:
            print("   " * (nivel + 1) + str(elemento))

        for subcategoria in nodo.subcategorias:
            self.mostrar(subcategoria, nivel + 1)
