from modelo.persona import Persona
from modelo.caja_atencion import CajaAtencion

def main():
    # 1. Inicializar la caja de atención
    caja = CajaAtencion()

    # 2. Crear 4 personas
    p1 = Persona("Ana Gómez", "12345678")
    p2 = Persona("Carlos Ruiz", "87654321")
    p3 = Persona("María López", "11223344")
    p4 = Persona("Diego Torres", "55667788")

    print("--- Registro de Llegadas ---")
    caja.agregar_persona(p1)
    caja.agregar_persona(p2)
    caja.agregar_persona(p3)
    caja.agregar_persona(p4)

    print("\n--- Atención de Clientes ---")
    caja.atender_siguiente()  # Atiende a Ana
    caja.atender_siguiente()  # Atiende a Carlos

    print("\n--- Estado de la Cola ---")
    siguiente = caja.proximo_turno()
    if siguiente:
        print(f"En espera: Turno #{siguiente.numero_turno} ({siguiente.persona.nombre})")
    else:
        print("No hay turnos pendientes.")

if __name__ == "__main__":
    main()
