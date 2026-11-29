
import json
import os

from models.ticket import Ticket


class JSONManager:

    def __init__(self, archivo="data/tickets.json"):
        self.archivo = archivo

    def guardar(self, tickets):
        datos = []

        for ticket in tickets:
            datos.append({
                "id": ticket.id,
                "titulo": ticket.titulo,
                "descripcion": ticket.descripcion,
                "solicitante": ticket.solicitante,
                "area": ticket.area,
                "prioridad": ticket.prioridad,
                "estado": ticket.estado,
                "fecha": ticket.fecha
            })

        os.makedirs(os.path.dirname(self.archivo), exist_ok=True)

        with open(self.archivo, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

    def cargar(self):
        if not os.path.exists(self.archivo):
            return []

        with open(self.archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        tickets = []

        for dato in datos:
            ticket = Ticket(
                dato["id"],
                dato["titulo"],
                dato["descripcion"],
                dato["solicitante"],
                dato["area"],
                dato["prioridad"],
                dato["estado"],
                dato["fecha"]
            )

            tickets.append(ticket)

        return tickets
