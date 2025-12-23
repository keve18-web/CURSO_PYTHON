from Services.Cliente.Cliente_Services import ClienteService


class PersonaController:
    def __init__(self):
        self.cliente_servicio = ClienteService()

    def Listar_Clientes(self):
        clientes = self.ClienteService.Listar_Clientes()
        for lista_clientes in clientes:
            print(lista_clientes)

    def Buscar_Cliente(self, dato):
        clientes = self.ClienteService.Buscar_Clientes(dato)
        for lista_cliente in clientes:
            print(lista_cliente)

    def Agregar_Cliente(self, nombre, apellido, membresia):
        nuevo_registro = ClienteService(
            nombre = nombre,
            apellido = apellido,
            membresia = membresia
        )
        resultado = self.ClienteService.Agregar_Clientes(nuevo_registro)
        print(resultado)
        self.Listar_Clientes()

    def Actualizar_Cliente(self,id, nombre, apellido, membresia):
        editar_registro = ClienteService(
            id_persona = id,
            nombre = nombre,
            apellido = apellido,
            membresia = membresia
        )
        resultado = self.ClienteService.Actualizar_Clientes(editar_registro)
        print(resultado)
        self.Listar_clientes()

    def Eliminar_Persona(self,id):
        resultado = self.ClienteService.Eliminar_Clientes(id)
        print(resultado)
        self.listar_clientes()