print('*** Sistema de Administración de Cuentas ***')

menu_1 = '1. crear cuenta'
menu_2 = '2. eliminar cuenta'
menu_3 = '3. salir'
salir = False

while not salir:
    print(f'''
                Menú:
                    {menu_1}
                    {menu_2}
                    {menu_3}
                ''')
    opcion = int(input('Elija una opción: '))
    if opcion == 1:
        mensaje = 'Creando tu cuenta'
    elif opcion == 2:
        mensaje = 'Eliminando cuenta'
    elif opcion == 3:
        mensaje = 'Saliendo del sistema'
        salir = True
    else:
        mensaje = 'Opción Invalida'
        salir = True
    print(f'Respuesta del sistema para la opción nro {opcion}: {mensaje} \n')
