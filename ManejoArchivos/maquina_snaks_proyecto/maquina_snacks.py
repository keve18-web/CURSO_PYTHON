from maquina_snaks_proyecto.servicio_snacks import ServicioSnaks
from maquina_snaks_proyecto.snack import Snack


class MaquinaSnacks:
    def __init__(self):
        self.servicio_snacks = ServicioSnaks()
        self.productos = []

    def maquinas_snacks(self):
        salir = False
        print('*** Maquina de Snacks ***')
        self.servicio_snacks.mostrar_snacks()
        while not salir:
            try:
                opcion = self.mostrar_menu()
                salir = self.ejecutar_opcion(opcion)
            except Exception as e:
                print(f'Ocurrio un error {e}')

    def mostrar_menu(self):
        print(f'''Menu:
                1. Comprar snack
                2. Mostrar ticket
                3. Agregar Nuevo Snack al Inventario
                4. Inventario Snacks
                5. Salir''')
        return int(input('Elige una opción: '))

    def ejecutar_opcion(self, opcion):
        if opcion == 1:
            self.comprar_snack()
        elif opcion == 2:
            self.mostrar_ticket()
        elif opcion == 3:
            self.agregar_snack()
        elif opcion == 4:
            self.servicio_snacks.mostrar_snacks()
        elif opcion == 5:
            print('Esta saliendo del sistema de venta de Snack...')
            return True
        else:
            print(f'La opción {opcion} ingresada no esta en el sistema')

    def comprar_snack(self):
        id_snack = int(input('Que snack quieres comprar (id)?: '))
        snacks = self.servicio_snacks.get_snacks()
        snack = next((snack for snack in snacks if snack.id_snack == id_snack), None)
        #print("DEBUG - atributos del snack:", vars(snack))  # muestra atributos del objeto
        #print("DEBUG - dir(snack):", [a for a in dir(snack) if not a.startswith('__')])

        if snack:
            self.productos.append(snack)
            print(f'Snack encontrado: {snack}')
        else:
            print(f'id snack no encontrado: {id_snack}')

    def mostrar_ticket(self):
        if not self.productos:
            print('No hay snacks en el ticket')
            return
        total = sum(snack._precio for snack in self.productos)
        print('--- ticket de Venta ---')
        for producto in self.productos:
            print(f'\t- {producto._nombre} - S/ {producto._precio:.2f}')
        print(f'\tTotal -> S/ {total:.2f}')

    def agregar_snack(self):
        nombre = input('Nombre del snack: ')
        precio = float(input('Precio del snack'))
        nuevo_snack = Snack(nombre, precio)
        self.servicio_snacks.agregar_snack(nuevo_snack)
        print('Snack agregado correctamente')

# Programa principal
if __name__ == '__main__':
    maquina_snack = MaquinaSnacks()
    maquina_snack.maquinas_snacks()