print('*** Funcion Sum y Next ***')

lista = [1, 2, 3, 4, 5]
# Suma de todos los elementos
resultado = sum(lista)
print(f'Resultado de Sum: {resultado}')
resultado = sum(lista, 20)
print(f'Resultado de Sum iniciando en 20: {resultado}')

# La funcion Next
iterador = iter(lista)
# Obtenemos el proximo elemento del iterador usando la funcion Next
print(f'Siguiente elemento del iterable: {next(iterador)}')
print(f'Siguiente elemento del iterable: {next(iterador)}')
print(f'Siguiente elemento del iterable: {next(iterador)}')
print(f'Siguiente elemento del iterable: {next(iterador)}')
print(f'Siguiente elemento del iterable: {next(iterador)}')
