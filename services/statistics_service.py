
class StatisticsService:

    @staticmethod
    def mostrar(tickets):
        if not tickets:
            print("No hay tickets registrados.")
            return

        total = len(tickets)

        estados = {}
        prioridades = {}
        areas = {}

        for ticket in tickets:
            estados[ticket.estado] = estados.get(ticket.estado, 0) + 1
            prioridades[ticket.prioridad] = prioridades.get(ticket.prioridad, 0) + 1
            areas[ticket.area] = areas.get(ticket.area, 0) + 1

        print("\n===== ESTADISTICAS =====")
        print("Total de tickets:", total)

        print("\nPor estado:")
        for estado, cantidad in estados.items():
            print(estado, ":", cantidad)

        print("\nPor prioridad:")
        for prioridad, cantidad in prioridades.items():
            print(prioridad, ":", cantidad)

        print("\nPor área:")
        for area, cantidad in areas.items():
            print(area, ":", cantidad)
