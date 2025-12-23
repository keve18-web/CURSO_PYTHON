print('*** Calculadora en Python ***')
salir = False
while not salir:
    print(f'''
                    Menú:
                        1. Suma
                        2. Resta
                        3. Multiplicación
                        4. División
                        5. Salir
                    ''')
    opcion = int(input('Ingrese una opción: '))
    if opcion < 5:
        dato_1 = float(input('Ingrese numero: '))
        dato_2 = float(input('Ingrese numero: '))
    if opcion == 1:
        resultado = dato_1 + dato_2
    elif opcion == 2:
        resultado = dato_1 - dato_2
    elif opcion == 3:
        resultado = dato_1 * dato_2
    elif opcion == 4:
        resultado = dato_1 / dato_2
    elif opcion == 5:
        resultado = 'Saliendo del sistema'
        salir = True
    else: resultado = 'Opción Inválida...'
    print(f'Resultado: {resultado}')