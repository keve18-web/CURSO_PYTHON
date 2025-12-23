class PersonaModelo:
    def __init__(self,id_persona = None, nombre = None, apellido = None, edad = None):
        self.id = id_persona
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def __repr__(self):
        return f'Personas(id = {self.id}, nombre = {self.nombre}, apellido = {self.apellido},edad = {self.edad})'