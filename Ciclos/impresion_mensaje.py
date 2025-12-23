print('*** Repetición de un Mensaje ***')
mensaje = input('Ingrese el mensaje: ')
repeticiones = int(input('Ingrese cantidad de repeticiones: '))
for i in range(repeticiones):
    print(f'{i} - {mensaje}')