print('*** Manejo de Sets ***')
# Crear un conjunto
mi_set = {1, 2, 3, 4, 5, 4}

# Agregar elementos al set
mi_set.add(7)
# Agregar elemto ya existente en el set
mi_set.add(1)
# Actualizando el set
mi_set.update([10,(4,'Hola',400.00),0])
#Remover elementos del set
mi_set.remove(2)
print(f'Resultado: {mi_set}')

# Iteramos los elementos del set
for elemento in mi_set:
    print(elemento, end=' ')

# Comprar si existe un elemento en el set
print(f'\nExiste el valor de 0 en el set? {0 in mi_set}')

# Obtener longitud del set
mi_set = len(mi_set)
print(f'Longitud del set: {mi_set}')