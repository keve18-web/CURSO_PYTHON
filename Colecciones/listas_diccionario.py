print('*** Listas con Diccionario ***')
personas = []
cantidad = int(input('Ingrese cantidad de registros: '))
for _ in range(cantidad):
    nombre = input('Ingrese su nombre: ').strip().upper()
    apellido = input('Ingrese su apellido: ').strip().upper()
    edad = int(input('Ingrese su edad: '))
    valores = {
        'nombre': nombre,
        'apellido' : apellido,
        'edad' : edad
    }
    personas.append(valores)
print(f'Personas agregadas: \n{personas}')
print('\n======= Libreta de Contactos =======')
# Accedemos a un diccionario desde una lista
for contador, detalle in enumerate(personas):
    print(f'''
    posición:{contador}
    Nombre: {detalle.get('nombre')}
    Apellido: {detalle.get('apellido')}
    Edad: {detalle.get('edad')}
        ''')

