print('*** Calculadora con funciones ***')
def sumar(numero1, numero2):
    return numero1 + numero2

def restar(numero1, numero2):
    return numero1 - numero2

def multiplicar(numero1, numero2):
    return numero1 * numero2

def dividir(numero1, numero2):
    return numero1 / numero2
salir = False

while not salir:
    print('''
    Menú:
          1. Sumar
          2. Restar
          3. Multiplicar
          4. Dividir
          5. Salir
        ''')
    opcion = int(input('Ingrese una opción: '))
    if opcion == 5:
        print('Saliendo de la calculadora...')
        salir = True
    elif opcion in [1, 2, 3, 4]:
        a = float(input('Ingrese valor1: '))
        b = float(input('Ingrese valor2: '))
        if opcion == 1:
            print(f'Respuesta de la opción: {opcion}. suma = {sumar(a,b)}')
        elif opcion == 2:
            print(f'Respuesta de la opción: {opcion}. resta = {restar(a,b)}')
        elif opcion == 3:
            print(f'Respuesta de la opción: {opcion}. multiplicación = {multiplicar(a,b)}')
        elif opcion == 4:
            print(f'Respuesta de la opción: {opcion}.  división =  {dividir(a,b)}')
    else: print('Opción ivalida....')