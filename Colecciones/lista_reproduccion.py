
print('*** Lista de Reproducción ***')
cantidad_canciones = int(input('Ingrese cantidad de caciones para la lista: '))
lista_canciones = []
# contador = 0

for lista in range(cantidad_canciones):
    cancion = input(f'Ingrese una canción {lista + 1}: ').upper()
    lista_canciones.append(cancion)
    lista_canciones.sort()
for playlist in lista_canciones:
    print(f'- {playlist}')
# Lo comentado funciona con el metodo while:
# while contador < cantidad_canciones:
    #     cancion = input('Ingrese una canción: ').upper()
    #     lista_canciones.append(cancion)
    #     lista_canciones.sort()
    #     resultado = lista_canciones
    #     contador += 1
    #     for cancion in lista_canciones:
# print(f'Lista de canciones ordenado: {resultado}')