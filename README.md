# POO 4TO Test Práctico de Modelado en Python

Repositorio con los casos prácticos de Programación Orientada a Objetos para el cuarto test práctico.

## Contenido

- `Caso-01-Sistema-Notas-Academicas.md` - Caso de estudio sobre un sistema de notas académicas.
- `Caso-02-Gestion-Turnos-Atencion.md` - Caso de estudio sobre gestión de turnos de atención.
- `Caso-03-Inventario-Tienda-Colegio.md` - Caso de estudio sobre inventario de tienda escolar.
- `Soluciones-Casos-Practica-Grupos.md` - Soluciones y ejemplo de modelado para los casos.

## Propósito

Este repositorio reúne la documentación de los ejercicios de modelado en Python para la asignatura de POO. Cada caso presenta:

- contexto y objetivo
- análisis y abstracción
- diseño de clases
- requisitos de implementación
- preguntas de comprobación

## Cómo usarlo

1. Abrir el caso en el que quieras trabajar.
2. Revisar el análisis de las entidades y el diseño de clases.
3. Implementar las clases y métodos indicados en Python.
4. Usar `Soluciones-Casos-Practica-Grupos.md` como referencia después de intentar resolverlo.

## Recomendaciones

- Emplea atributos privados con `self._...` y propiedades.
- Mantén las responsabilidades de cada clase bien separadas.
- Añade validaciones básicas según el caso (por ejemplo, no permitir stock negativo o notas inválidas).

## Nota

Este repositorio no incluye código fuente Python directo, solo los casos y su documentación. Puedes crear nuevos archivos `.py` para desarrollar las soluciones localmente.

¿Por qué el turno se modela como objeto separado?Porque el Turno posee identidad y ciclo de vida propios. Contiene metadatos específicos del proceso de atención (como el número consecutivo o la hora de llegada) que no pertenecen a los datos personales de la entidad Persona.¿Qué operación representa el comportamiento FIFO?La operación self.__turnos_pendientes.pop(0) en Python. Esta remueve y retorna el primer elemento de la lista (índice 0), garantizando que el primero en llegar sea el primero en ser atendido.¿Qué ocurre si no hay más personas en la cola?El método esta_vacia() valida la longitud de la lista. Si está en cero, evita errores de desbordamiento de índice (IndexError), notificando al sistema que no hay clientes en espera y retornando None.Si deseas llevar este sistema al siguiente nivel, puedo ayudarte a guardar el histórico de turnos atendidos o implementar múltiples cajas de atención simultáneas. ¿Hacia dónde te gustaría orientar la mejora?