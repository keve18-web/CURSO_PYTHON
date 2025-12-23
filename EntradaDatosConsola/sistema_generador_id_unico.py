from random import randint

print(f'*** Sistema Generador ID Único ***')
nombre = input(f'Ingrese un nombre: ')
apellido = input(f'Ingrese un apellido: ')
anio = input(f'Ingrese año de nacimiento: ')
valor_aleatorio = randint(1000,9999)
print(f'-------------------------------------------')
print(f'Su nombre es: {nombre.upper()}')
print(f'Su apellido es: {apellido.upper()}')
print(f'Valor aleatorio: {valor_aleatorio}')
print(f'Este es su usuario: {nombre.upper()[0:2]}{apellido.upper()[0:2]}{anio[2:4]}{valor_aleatorio}')