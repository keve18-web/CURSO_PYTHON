class ClienteModelo:
    def __init__(self,id_persona = None, nombre_cliente = None,
                 apellido_cliente = None, membresia = None):
        self.id = id_persona
        self.nombre = nombre_cliente
        self.apellido = apellido_cliente
        self.membresia = membresia

    def __repr__(self):
        return f'Cliente(id = {self.id}, nombre = {self.nombre}, apellido = {self.apellido},edad = {self.membresia})'