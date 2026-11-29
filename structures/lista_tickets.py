
class ListaTickets:

    def __init__(self):
        self.__tickets = []

    def insertar(self, ticket):
        if self.buscar_por_id(ticket.id) is not None:
            return False

        self.__tickets.append(ticket)
        return True

    def buscar_por_id(self, id):
        for ticket in self.__tickets:
            if ticket.id == id:
                return ticket
        return None

    def buscar_por_titulo(self, titulo):
        resultados = []

        for ticket in self.__tickets:
            if titulo.lower() in ticket.titulo.lower():
                resultados.append(ticket)

        return resultados

    def modificar(self, id, datos):
        ticket = self.buscar_por_id(id)

        if ticket is None:
            return False

        for atributo, valor in datos.items():
            if hasattr(ticket, atributo):
                setattr(ticket, atributo, valor)

        return True

    def eliminar(self, id):
        ticket = self.buscar_por_id(id)

        if ticket is None:
            return None

        self.__tickets.remove(ticket)
        return ticket

    def listar(self):
        return self.__tickets.copy()

    def cantidad(self):
        return len(self.__tickets)
