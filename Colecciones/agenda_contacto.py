print('*** Agenda de Contactos ***')

agenda = {}
cantidad_registro = int(input('Ingrese cantidad de registros para la agenda: '))
for registro in range(cantidad_registro):
    nombre = input('Ingrese nombre: ')
    telefono = int(input('Ingrese número de télefono: '))
    email = input('Ingrese correo electrónico: ')
    direccion = input('Ingrese dirección: ')
    nombre_agenda = {
        'telefono': telefono,
        'correo': email,
        'direccion': direccion
    }
    agenda[nombre] = nombre_agenda
print(f'Resultado: Agenda = {agenda}')

# Eliminar un nombre de la agenda
del_nombre = input('Ingrese nombre para eliminar de la agenda: ')
del agenda[del_nombre]
print(f'Resultado: Se elimino a {del_nombre} de la agenda...')
for nombre, detalle in agenda.items():
    print(f'''Nombre: {nombre}
    telefono: {detalle.get('telefono')}
    correo: {detalle.get('correo')}
    direccion: {detalle.get('direccion')}
            ''')
