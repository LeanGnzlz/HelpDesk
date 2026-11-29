
class Ticket:

    def __init__(
        self,
        id,
        titulo,
        descripcion,
        solicitante,
        area,
        prioridad,
        estado,
        fecha
    ):
        self.__id = id
        self.__titulo = titulo
        self.__descripcion = descripcion
        self.__solicitante = solicitante
        self.__area = area
        self.__prioridad = prioridad
        self.__estado = estado
        self.__fecha = fecha

    @property
    def id(self):
        return self.__id

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self, valor):
        self.__titulo = valor

    @property
    def descripcion(self):
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor):
        self.__descripcion = valor

    @property
    def solicitante(self):
        return self.__solicitante

    @solicitante.setter
    def solicitante(self, valor):
        self.__solicitante = valor

    @property
    def area(self):
        return self.__area

    @area.setter
    def area(self, valor):
        self.__area = valor

    @property
    def prioridad(self):
        return self.__prioridad

    @prioridad.setter
    def prioridad(self, valor):
        self.__prioridad = valor

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, valor):
        self.__estado = valor

    @property
    def fecha(self):
        return self.__fecha

    def __str__(self):
        return (
            f"Ticket #{self.__id} | "
            f"{self.__titulo} | "
            f"{self.__area} | "
            f"{self.__prioridad} | "
            f"{self.__estado}"
        )
