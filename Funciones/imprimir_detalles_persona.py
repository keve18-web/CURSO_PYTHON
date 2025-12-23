print('*** Imprimir detalles de una persona usango kwargs ***')

def print_detalle_persona(**kwargs):
    print(f'\nValores recibidos')
    for llave, valor in kwargs.items():
        print(f'{llave}:{valor}')
# Llamamos a la función
print_detalle_persona(nombre = 'Kevin', edad = 33, ciudad = 'Casma')
print_detalle_persona(nombre = 'Andrea', edad = 28, puesto = 'Licenciada en enfermeria')
