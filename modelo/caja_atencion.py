from modelo.persona import Persona
from modelo.turno import Turno

class CajaAtencion:
    def __init__(self):
        self.__turnos_pendientes: list[Turno] = []
        self.__contador_turnos = 0

    def agregar_persona(self, persona: Persona) -> None:
        self.__contador_turnos += 1
        nuevo_turno = Turno(persona, self.__contador_turnos)
        self.__turnos_pendientes.append(nuevo_turno)
        print(f"Ticket emitido: Turno #{nuevo_turno.numero_turno} para {persona.nombre}")

    def atender_siguiente(self) -> Turno | None:
        if self.esta_vacia():
            print("No hay clientes en espera.")
            return None
        # FIFO: pop(0) extrae el primer elemento insertado
        turno_atendido = self.__turnos_pendientes.pop(0)
        print(f"Llamando al Turno #{turno_atendido.numero_turno}: {turno_atendido.persona.nombre}")
        return turno_atendido

    def esta_vacia(self) -> bool:
        return len(self.__turnos_pendientes) == 0

    def proximo_turno(self) -> Turno | None:
        if self.esta_vacia():
            return None
        return self.__turnos_pendientes[0]
