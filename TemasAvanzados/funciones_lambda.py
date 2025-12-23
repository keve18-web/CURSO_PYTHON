from functools import reduce
from textwrap import shorten

print('*** Funciones Lambda ***')

# Función cuadrado sin usar lambda
def cuadrado(x):
    return x ** 2

print(f'El cuadrado de 5 es: {cuadrado(5)}')

# Función Lambda (anonima)
cuadrado_lambda = lambda x: x ** 2
print(f'funcion lambda: {cuadrado_lambda(6)}')

# Con map y lambda
# Creamos una lista de numeros
numeros = [1, 2, 3, 4, 5]

# Aplicar una función lambda para obtener el cuadrado de cada numero

cuadrados = list(map(lambda x: x ** 2 , numeros))

print(f'Resultado de lambda con map: {cuadrados}')

# Con filter y lambda
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(f'resultados de lambda con filter: {pares}')

# Reduce y map
suma = reduce(lambda x, y: x + y , numeros)
print(f'Resultado de Reduce y lambda: {suma}')
