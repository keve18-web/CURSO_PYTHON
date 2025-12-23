print('*** Diccionario en Python ***')
# Creamos un dict de persona con clave y valor
persona = {
    'nombre': 'Kevin',
    'edad': 33,
    'nacionalidad': 'Peruana'
}

print(f'Resultado: {persona}')

# Acceder a los elementos del diccionario
print(f'nombre: {persona['nombre']}')
print(f'edad: {persona.get('edad')}')
print(f'nacionalidad: {persona.get('nacionalidad')}')

# Agregar o actualizar elementos
persona['ciudad'] = 'Casma'
print(f'Resultado agregar un dit: {persona}\n')
persona['ciudad'] = 'Casmaaaaa'
print(f'Resultado actualizar un dit: {persona}')

# Eliminar un elemento
del persona['edad']
print(f'Resultado eliminar un elemento con del: {persona}')

persona.pop('ciudad')
print(f'Resultado eliminar un elemento con pop: {persona}')

# Interactuar los elementos de un dict (llave, valor)
for llave, valor in persona.items():
    print(f'Llave: {llave}\nvalor: {valor}')

# Obtener los valores
for valor in persona.values():
    print(f'- valor: {valor}')

# Obtener los valores
for valor in persona.keys():
    print(f'- llave: {llave}')