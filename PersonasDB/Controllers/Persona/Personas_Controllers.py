from Models.Persona.Personas_Model import PersonaModelo
from Services.Persona.Personas_Services import PersonaService


class PersonaController:
    def __init__(self):
        self.persona_servicio = PersonaService()

    def Listar_Personas(self):
        personas = self.persona_servicio.Listar_Personas()
        for lista_persona in personas:
            print(lista_persona)

    def Buscar_Persona(self, dato):
        personas = self.persona_servicio.Buscar_Personas(dato)
        for lista_persona in personas:
            print(lista_persona)

    def Agregar_Persona(self, nombre, apellido, edad):
        nuevo_registro = PersonaModelo(
            nombre = nombre,
            apellido = apellido,
            edad = edad
        )
        resultado = self.persona_servicio.Agregar_Persona(nuevo_registro)
        print(resultado)
        self.Listar_Personas()

    def Actualizar_Persona(self,id, nombre, apellido, edad):
        editar_registro = PersonaModelo(
            id_persona = id,
            nombre = nombre,
            apellido = apellido,
            edad = edad
        )
        resultado = self.persona_servicio.Actualizar_Persona(editar_registro)
        print(resultado)
        self.Listar_Personas()

    def Eliminar_Persona(self,id):
        resultado = self.persona_servicio.Eliminar_Personas(id)
        print(resultado)
        self.Listar_Personas()