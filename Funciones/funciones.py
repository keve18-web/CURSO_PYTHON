print('*** Funciones en Python ***')

# Definir una función
def saludar ():
    print(f'Te saludo desde adentro de una funcion')
saludar()

# Definir una función dinámica
def saludar (mensaje:str):
    print(f'{mensaje}')
saludar('Hola Mundo, te saludo desde una funcion dinamica')