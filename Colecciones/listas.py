print('*** Manejo de Listas ***')

lista = [1, 2, 3, 4, 5]

print(f'{lista} -> lista original')

# Largo de una lista
print(f'Largo de la lista: {len(lista)}')

# Acceder a los elementos de la lista por indice
print(f'Accedemos al valor del indice 4: valor -> {lista[4]}')
print(f'Accedemos al ultimo indice de la lista con negativos: valor -> {lista[-1]}')
# modificar valor de una lista
lista[1] = 50
print(f'modificamos el valor del indice 1: {lista[1]}')

# Agregar un nuevo elemento al final de la lista

lista.append(200)
print(f'Agregamos un elemento nuevo al final de la lista: {lista} -> el 200')

# Añadir un nuevo elemento en un indice especifico

lista.insert(3,500)
print(f'Agregamos un elemento nuevo con un indice especifico : {lista} -> indice 3 - 500')

# Remover un nuevo elemento de la lista
# usando el metodo remove

lista.remove(500)
print(f'Remover un elemento de la lista: {lista} -> el valor 500')

# usando el metodo pop

lista.pop(1)
print(f'Remover un elemento de la lista con indice: {lista} -> indice 1 - valor -> 50')

# usando la palabra del

del lista[3]
print(f'Remover un elemento de la lista usando la palabra "del" con el indice: {lista} indice 3 -> el valor 5')

# Obtener Sublistas

sublista = lista[1:3] #genera una sublista del indice 1 al 2 (3 no se incluye)
print(f'Mostramos Sublista: {sublista}')