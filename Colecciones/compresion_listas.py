print('*** Compresión Listas ***')

# Una lista con el cuadrado de cada número
numeros = [1, 2, 3, 4, 5]
cuadrados = [x ** 2 for x in numeros]
print(f'Resultado Nros al cuadrado: {cuadrados}')

# Lista de números pares
numeros = range(10 + 1)
pares = [x for x in numeros if x % 2 == 0]
print(f'\nResultados Pares: {pares}')

# Lista saludando a cada nombre
nombres = ['Kevin', 'Andrea', 'Zulmi']
saludando = [f'Hola {nombre}' for nombre in nombres]
print(saludando)