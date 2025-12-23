from pyexpat.errors import messages

print('*** Lista de Suscriptores ***')
#lista_suscriptores = []
correo_set = set()
cant_suscriptores = int(input('Ingrese cantidad de suscriptores: '))
for _ in range(cant_suscriptores):
    email = input(f'Ingrese su Email {_ + 1}: ')
    suscribe_boletin = input(f'Desea suscribirse al boletin (Si/No)?: ')

    if suscribe_boletin.strip().lower() == "si":
        correo_set.add(email)
        mensaje = 'Se agrego su correo a la lista de correos: '
        #lista_suscriptores.append(correo_set)
    else:
        mensaje = 'No se agrego su correo por no suscribirse al boletin: '
print(f'Respuesta del sistema=> {mensaje} \n{correo_set}')

# Eliminamos un correo de suscriptor
del_email = input('Ingrese un email a eliminar: ')
correo_set.remove(del_email)
mensaje = f'Correo eliminado: {del_email}'
print(f'Respuesta del sistema => {mensaje}\n{correo_set}')
print(f'Cantidad total de correos suscriptos: {len(correo_set)}')
# Mostramos todos los correos de suscripcion
print(f'\n========Lista de Suscriptores===========\n')
for i in correo_set:
    mensaje = i
    print(f'- {mensaje}')