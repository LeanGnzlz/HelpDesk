# HelpDesk - Sistema de Gestión de Incidencias IT

## Descripción

HelpDesk es una aplicación de consola desarrollada en Python para administrar
incidencias de soporte técnico informático.

Permite registrar, consultar, modificar, eliminar y organizar tickets,
incorporando distintas estructuras de datos y algoritmos de búsqueda.

## Funcionalidades

- Registro, modificación y eliminación de tickets.
- Búsqueda secuencial por ID y título.
- Organización de tickets mediante un árbol de categorías.
- Búsqueda mediante árbol binario de búsqueda (BST).
- Comparación de cantidad de comparaciones entre lista y BST.
- Recorrido inorden del árbol binario.
- Atención de tickets mediante una cola.
- Deshacer operaciones mediante una pila.
- Estadísticas de tickets por estado, prioridad y área.
- Persistencia de información mediante archivos JSON.

## Estructuras de datos implementadas

- Lista: almacenamiento y administración de tickets.
- Árbol general: organización jerárquica de categorías.
- Árbol binario de búsqueda: búsqueda eficiente por ID.
- Pila: historial de operaciones para permitir deshacer acciones.
- Cola: administración de tickets pendientes de atención.

Todas estas estructuras fueron implementadas manualmente.

## Tecnologías

- Python 3
- Programación orientada a objetos (POO)
- Archivos JSON
- Git y GitHub

## Requisitos

Tener Python 3 instalado.

No se requieren librerías externas.

## Ejecución

Desde la carpeta principal del proyecto, ejecutar:

```bash
python main.py