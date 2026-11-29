
from datetime import date

from models.ticket import Ticket
from structures.lista_tickets import ListaTickets
from structures.arbol_categorias import ArbolCategorias
from structures.arbol_binario import ArbolBinario
from structures.cola import Cola

from services.ticket_service import TicketService
from services.statistics_service import StatisticsService
from services.search_service import SearchService

from persistence.json_manager import JSONManager


# --------------------------------------------------
# CONFIGURACION
# --------------------------------------------------

json_manager = JSONManager()
lista_tickets = ListaTickets()
ticket_service = TicketService(lista_tickets)


# --------------------------------------------------
# DATOS DE PRUEBA
# --------------------------------------------------

def generar_tickets_iniciales():
    titulos = [
        "Equipo no enciende",
        "Error al iniciar Windows",
        "Problema de conexion",
        "Restablecer contraseña",
        "Impresora sin respuesta",
        "Aplicacion bloqueada",
        "Internet lento",
        "Acceso denegado",
        "Pantalla azul",
        "Error de instalacion"
    ]

    descripciones = [
        "El equipo presenta una falla durante su funcionamiento.",
        "El usuario informa un error al utilizar el sistema.",
        "Se solicita revisar el problema y encontrar una solucion."
    ]

    solicitantes = [
        "Juan Perez", "Maria Lopez", "Carlos Gomez",
        "Ana Rodriguez", "Pedro Fernandez", "Lucia Torres"
    ]

    areas = ["Hardware", "Software", "Redes", "Seguridad"]
    prioridades = ["Baja", "Media", "Alta", "Critica"]
    estados = ["Abierto", "En proceso", "Cerrado"]

    for i in range(30):
        ticket = Ticket(
            i + 1,
            titulos[i % len(titulos)],
            descripciones[i % len(descripciones)],
            solicitantes[i % len(solicitantes)],
            areas[i % len(areas)],
            prioridades[i % len(prioridades)],
            estados[i % len(estados)],
            str(date.today())
        )
        lista_tickets.insertar(ticket)


# --------------------------------------------------
# ESTRUCTURAS AUXILIARES
# --------------------------------------------------


def construir_arbol_binario():
    arbol = ArbolBinario()

    tickets = sorted(
        lista_tickets.listar(),
        key=lambda ticket: ticket.id
    )

    def insertar_medianas(inicio, fin):
        if inicio > fin:
            return

        medio = (inicio + fin) // 2
        ticket = tickets[medio]

        arbol.insertar(ticket.id, ticket)

        insertar_medianas(inicio, medio - 1)
        insertar_medianas(medio + 1, fin)

    insertar_medianas(0, len(tickets) - 1)

    return arbol



def construir_arbol_categorias():
    arbol = ArbolCategorias()

    rutas = {
        "Hardware": ["Hardware", "Equipos e impresoras"],
        "Software": ["Software", "Aplicaciones y sistemas"],
        "Redes": ["Redes", "Conectividad"],
        "Seguridad": ["Seguridad y acceso", "Autenticacion"]
    }

    for ticket in lista_tickets.listar():
        ruta = rutas.get(ticket.area)

        if ruta is not None:
            arbol.agregar_categoria(ruta)
            arbol.agregar_ticket(ruta, ticket)

    return arbol


def construir_cola_atencion():
    cola = Cola()

    for ticket in lista_tickets.listar():
        if ticket.estado == "Abierto":
            cola.encolar(ticket.id)

    return cola


# --------------------------------------------------
# OPERACIONES
# --------------------------------------------------

def listar_tickets():
    tickets = lista_tickets.listar()

    if not tickets:
        print("\nNo hay tickets registrados.")
        return

    print("\n========== LISTADO DE TICKETS ==========")

    for ticket in tickets:
        print(ticket)
        print("Solicitante:", ticket.solicitante)
        print("Descripcion:", ticket.descripcion)
        print("Fecha:", ticket.fecha)
        print("---------------------------------------")


def registrar_ticket():
    print("\n========== REGISTRAR TICKET ==========")

    try:
        nuevo_id = max(
            [ticket.id for ticket in lista_tickets.listar()],
            default=0
        ) + 1

        titulo = input("Titulo: ").strip()
        descripcion = input("Descripcion: ").strip()
        solicitante = input("Solicitante: ").strip()

        print("Areas: Hardware / Software / Redes / Seguridad")
        area = input("Area: ").strip().capitalize()

        if area not in ["Hardware", "Software", "Redes", "Seguridad"]:
            print("Area no valida.")
            return

        print("Prioridades: Baja / Media / Alta / Critica")
        prioridad = input("Prioridad: ").strip().capitalize()

        if prioridad not in ["Baja", "Media", "Alta", "Critica"]:
            print("Prioridad no valida.")
            return

        ticket = Ticket(
            nuevo_id,
            titulo,
            descripcion,
            solicitante,
            area,
            prioridad,
            "Abierto",
            str(date.today())
        )

        if ticket_service.registrar(ticket):
            json_manager.guardar(lista_tickets.listar())
            print("Ticket registrado correctamente.")
            print("ID asignado:", nuevo_id)

    except ValueError:
        print("Se produjo un error al registrar el ticket.")


def modificar_ticket():
    print("\n========== MODIFICAR TICKET ==========")

    try:
        id_ticket = int(input("ID del ticket: "))
        ticket = lista_tickets.buscar_por_id(id_ticket)

        if ticket is None:
            print("No se encontro el ticket.")
            return

        print("Deje el campo vacio para conservar el valor actual.")

        titulo = input(f"Titulo ({ticket.titulo}): ").strip()
        descripcion = input("Nueva descripcion: ").strip()
        solicitante = input(f"Solicitante ({ticket.solicitante}): ").strip()
        prioridad = input(f"Prioridad ({ticket.prioridad}): ").strip()
        estado = input(f"Estado ({ticket.estado}): ").strip()

        if prioridad and prioridad.capitalize() not in [
            "Baja", "Media", "Alta", "Critica"
        ]:
           print("Prioridad no valida.")
           return

        if estado and estado.capitalize() not in [
            "Abierto", "En proceso", "Cerrado"
        ]:
           print("Estado no valido.")
           return

        datos = {}

        if titulo:
            datos["titulo"] = titulo
        if descripcion:
            datos["descripcion"] = descripcion
        if solicitante:
            datos["solicitante"] = solicitante
        if prioridad:
            datos["prioridad"] = prioridad.capitalize()
        if estado:
            datos["estado"] = estado.capitalize()

        if not datos:
            print("No se realizaron modificaciones.")
            return

        if ticket_service.modificar(id_ticket, datos):
            json_manager.guardar(lista_tickets.listar())
            print("Ticket modificado correctamente.")

    except ValueError:
        print("Ingrese un ID valido.")


def eliminar_ticket():
    print("\n========== ELIMINAR TICKET ==========")

    try:
        id_ticket = int(input("ID del ticket: "))

        if ticket_service.eliminar(id_ticket):
            json_manager.guardar(lista_tickets.listar())
            print("Ticket eliminado correctamente.")
        else:
            print("No se encontro el ticket.")

    except ValueError:
        print("Ingrese un ID valido.")


def buscar_por_id():
    print("\n========== BUSQUEDA POR ID ==========")

    try:
        id_ticket = int(input("Ingrese el ID: "))

        ticket, comparaciones = SearchService.busqueda_secuencial(
            lista_tickets.listar(),
            id_ticket
        )

        print("Comparaciones realizadas:", comparaciones)

        if ticket is not None:
            print("Resultado:", ticket)
        else:
            print("No se encontro el ticket.")

    except ValueError:
        print("Ingrese un ID valido.")


def buscar_por_titulo():
    print("\n========== BUSQUEDA POR TITULO ==========")

    texto = input("Ingrese el titulo o parte del titulo: ").strip().lower()

    if not texto:
        print("Debe ingresar un texto.")
        return

    resultados = []
    comparaciones = 0

    for ticket in lista_tickets.listar():
        comparaciones += 1

        if texto in ticket.titulo.lower():
            resultados.append(ticket)

    print("Comparaciones realizadas:", comparaciones)

    if resultados:
        for ticket in resultados:
            print(ticket)
    else:
        print("No se encontraron coincidencias.")


def mostrar_arbol_categorias():
    print("\n========== ARBOL DE CATEGORIAS ==========")

    arbol = construir_arbol_categorias()
    arbol.mostrar()


def comparar_busquedas():
    print("\n========== COMPARACION DE ESTRUCTURAS ==========")

    try:
        id_ticket = int(input("Ingrese el ID a buscar: "))

        arbol = construir_arbol_binario()

        SearchService.comparar(
            lista_tickets.listar(),
            arbol,
            id_ticket
        )

    except ValueError:
        print("Ingrese un ID valido.")



def mostrar_recorrido_inorden():
    print("\n========== RECORRIDO INORDEN DEL BST ==========")

    arbol = construir_arbol_binario()
    resultado = arbol.inorden()

    if not resultado:
        print("El arbol esta vacio.")
        return

    for ticket in resultado:
        print(ticket)



def atender_siguiente():
    print("\n========== ATENCION DE TICKETS ==========")

    cola = construir_cola_atencion()

    if cola.esta_vacia():
        print("No hay tickets abiertos para atender.")
        return

    id_ticket = cola.desencolar()
    ticket = lista_tickets.buscar_por_id(id_ticket)

    if ticket is None:
        print("No se encontro el ticket.")
        return

    ticket_service.modificar(
        id_ticket,
        {"estado": "En proceso"}
    )

    json_manager.guardar(lista_tickets.listar())

    print("Ticket enviado a atencion:")
    print(ticket)


def deshacer_operacion():
    print("\n========== DESHACER OPERACION ==========")

    if ticket_service.deshacer():
        json_manager.guardar(lista_tickets.listar())
        print("Ultima operacion deshecha correctamente.")
    else:
        print("No hay operaciones para deshacer.")


def mostrar_estadisticas():
    print("\n========== ESTADISTICAS ==========")

    StatisticsService.mostrar(lista_tickets.listar())


# --------------------------------------------------
# MENU PRINCIPAL
# --------------------------------------------------

def mostrar_menu():
    print("\n")
    print("========================================")
    print("       SISTEMA HELPDESK - SOPORTE IT")
    print("========================================")
    print("1. Listar tickets")
    print("2. Registrar ticket")
    print("3. Modificar ticket")
    print("4. Eliminar ticket")
    print("5. Buscar ticket por ID")
    print("6. Buscar ticket por titulo")
    print("7. Mostrar arbol de categorias")
    print("8. Comparar busquedas: Lista vs BST")
    print("9. Atender siguiente ticket")
    print("10. Deshacer ultima operacion")
    print("11. Mostrar estadisticas")
    print("12. Recorrido inorden del BST")
    print("13. Guardar datos")
    print("0. Salir")
    print("========================================")


def iniciar_sistema():
    tickets_guardados = json_manager.cargar()

    if tickets_guardados:
        for ticket in tickets_guardados:
            lista_tickets.insertar(ticket)

        print(f"Se cargaron {len(tickets_guardados)} tickets desde JSON.")

    else:
        generar_tickets_iniciales()
        json_manager.guardar(lista_tickets.listar())
        print("Se generaron 30 tickets iniciales.")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            listar_tickets()

        elif opcion == "2":
            registrar_ticket()

        elif opcion == "3":
            modificar_ticket()

        elif opcion == "4":
            eliminar_ticket()

        elif opcion == "5":
            buscar_por_id()

        elif opcion == "6":
            buscar_por_titulo()

        elif opcion == "7":
            mostrar_arbol_categorias()

        elif opcion == "8":
            comparar_busquedas()

        elif opcion == "9":
            atender_siguiente()

        elif opcion == "10":
            deshacer_operacion()

        elif opcion == "11":
            mostrar_estadisticas()

        elif opcion == "12":
            mostrar_recorrido_inorden()

        elif opcion == "13":
            json_manager.guardar(lista_tickets.listar())
            print("Datos guardados correctamente.")

        elif opcion == "0":
            json_manager.guardar(lista_tickets.listar())
            print("Datos guardados. Cerrando HelpDesk.")
            break

        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    iniciar_sistema()
