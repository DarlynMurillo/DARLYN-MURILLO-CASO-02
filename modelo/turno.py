from modelo.persona import Persona

class Turno:
    def __init__(self, persona: Persona, numero_turno: int):
        self.__persona = persona
        self.__numero_turno = numero_turno

    @property
    def persona(self) -> Persona:
        return self.__persona

    @property
    def numero_turno(self) -> int:
        return self.__numero_turno



    


    
    

    
