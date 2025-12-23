print(f'*** Receta de Cocina ***')
nombre_receta = input('Ingrese Nombre de la Receta: ')
ingredientes = input('Ingrese los ingredientes: ')
tiempo_preparar = int(input('Ingrese el tiempo preparacion (min): '))
dificultad = input('Dificultad (Fácil, Media, Alta): ')

print(f'---------------------------------------------')

print(f'Nombre de la Receta: {nombre_receta}')
print(f'Ingredientes: {ingredientes.split(',')}')
print(f'Tiempo de preparación: {tiempo_preparar}')
print(f'Dificultad: {dificultad}')