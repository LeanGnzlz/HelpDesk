
import copy

from structures.pila import Pila


class TicketService:

    def __init__(self, lista):
        self.lista = lista
        self.historial = Pila()

    def registrar(self, ticket):
        if self.lista.insertar(ticket):
            self.historial.apilar(("eliminar", ticket.id))
            return True
        return False

    def modificar(self, id, datos):
        ticket = self.lista.buscar_por_id(id)

        if ticket is None:
            return False

        anterior = copy.deepcopy(ticket)
        self.historial.apilar(("restaurar", anterior))

        return self.lista.modificar(id, datos)

    def eliminar(self, id):
        ticket = self.lista.buscar_por_id(id)

        if ticket is None:
            return False

        anterior = copy.deepcopy(ticket)
        self.historial.apilar(("reinsertar", anterior))

        self.lista.eliminar(id)
        return True

    def deshacer(self):
        operacion = self.historial.desapilar()

        if operacion is None:
            return False

        tipo, dato = operacion

        if tipo == "eliminar":
            self.lista.eliminar(dato)

        elif tipo == "restaurar":
            self.lista.modificar(dato.id, {
                "titulo": dato.titulo,
                "descripcion": dato.descripcion,
                "solicitante": dato.solicitante,
                "area": dato.area,
                "prioridad": dato.prioridad,
                "estado": dato.estado
            })

        elif tipo == "reinsertar":
            self.lista.insertar(dato)

        return True
