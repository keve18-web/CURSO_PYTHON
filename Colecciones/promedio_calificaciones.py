print('*** Sistema Promedio de Calificaciones ***')

numero_calificaciones = int(input('Proporciona el nro. de calificaciones a evaluar: '))
lista = []
for calificacion in range(numero_calificaciones):
    nota = int(input(f'Calificacion{[calificacion + 1]} = '))
    lista.append(nota)
    suma = sum(lista) / numero_calificaciones
print(f'\nlista de notas: {lista} \n')
print(f'Promedio de notas: {suma}')
