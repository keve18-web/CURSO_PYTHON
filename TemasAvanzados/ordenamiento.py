print('*** Ordenamiento en python ***')
# Sintaxis: soted(iterable, key = None, reverse = False
empleados = ['Zavaleta','Alba','Caceres']
# Ordenar la lista
empleado_ordenado = sorted(empleados)
print(f'Empleados ordenados:{empleado_ordenado}')

# Ordenar un diccionario (una llave)
empleados_dict = [
    {'nombre': 'Kevin', 'salario': 2000},
    {'nombre': 'Andrea', 'salario': 1800},
    {'nombre': 'Betty', 'salario': 1500},
    {'nombre': 'Ana', 'salario': 3000},
]
empleados_dict_ordenado = sorted(empleados_dict, key= lambda x: x['nombre'])
print(f'Dict de empleados ordenados: {empleados_dict_ordenado}')