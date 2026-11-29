
class SearchService:

    @staticmethod
    def busqueda_secuencial(tickets, id):
        comparaciones = 0

        for ticket in tickets:
            comparaciones += 1

            if ticket.id == id:
                return ticket, comparaciones

        return None, comparaciones

    @staticmethod
    def comparar(tickets, arbol, id):
        resultado_lista, comparaciones_lista = (
            SearchService.busqueda_secuencial(tickets, id)
        )

        resultado_arbol, comparaciones_arbol = arbol.buscar(id)

        print("\n===== COMPARACION DE BUSQUEDAS =====")

        print("ID buscado:", id)

        print("\nBusqueda secuencial:")
        print("Resultado:", resultado_lista)
        print("Comparaciones:", comparaciones_lista)

        print("\nBusqueda BST:")
        print("Resultado:", resultado_arbol)
        print("Comparaciones:", comparaciones_arbol)
