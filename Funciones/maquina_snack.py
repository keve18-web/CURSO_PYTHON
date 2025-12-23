print('*** Sistema de Máquina de Snack ***')
lista_snack_compra = []
lista_snack = [
    {'id' : 1, 'nombre' : 'Papas Layz', 'precio' : 2.00},
    {'id': 2, 'nombre': 'Takis', 'precio': 2.50},
    {'id': 3, 'nombre': 'Pikeo', 'precio': 5.00},
    {'id': 4, 'nombre': 'Chetos', 'precio': 3.00},
    {'id': 5, 'nombre': 'Chisitos', 'precio': 1.50}
    ]
salir = False

def mostrar_lista_snack():
    for snack in lista_snack:
        print('\n')
        print(f'Código: {snack['id']} || Nombre: {snack['nombre']} || Precio: {snack['precio']}')
def comprar_snack(codigo):
    for snack in lista_snack:
        if snack['id'] == codigo:
            lista_snack_compra.append(snack)
            print(f'Has agregado {snack['nombre']} a tu compra.')
            break
def mostrar_ticket():
    print('\n')
    print('*** Boleta de Venta ***')
    for snack in lista_snack_compra:
        print
        codigo = snack['id']
        nombre = snack['nombre']
        precio = snack['precio']
        print(f"   {codigo}       {nombre:<12}   S/ {precio:.2f}")
    # Calcular el total fuera del bucle
    total = sum(snack['precio'] for snack in lista_snack_compra)
    print(f'''
                        __________
    Total a pagar:          S/{total:.2f}
            ''')
def salir_maquina():
    print('Estas saliendo del sistema de venta de Snack...')

while not salir:
    print('''
    Menú de Snack:
          1. Mostrar Snacks
          2. Comprar Snacks
          3. Mostrar Ticket
          4. Salir
        ''')
    opcion = int(input('Ingrese una opcion: '))
    if opcion == 1:
        mostrar_lista_snack()
    elif opcion == 2:
        cantidad = int(input('Cuantos snack comprara: '))
        for _ in range(cantidad):
            codigo = int(input('Ingrese Código de snack: '))
            comprar_snack(codigo)
    elif opcion == 3:
        mostrar_ticket()
    elif opcion == 4:
        salir_maquina()
        salir = True
    else:print('Opción invalida....')
