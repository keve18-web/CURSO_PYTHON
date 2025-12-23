# *args - Argumens - tupla
# **kwargs - keyword arguments (key,value) como un dict
print('*** Argumentos variables en forma de dict ***')
def superheroe(nombre, *args, **kwargs):
    print(f'Superheroe: {nombre} - {args} - Más info: {kwargs}')

#Llamamos la función:
superheroe('Thor','Rayos','Volar',edad = 30, empresa = 'Marvel')

# Es opcional enviar argumentos variables
superheroe('Mi vecina', edad = 25, cabello = 'Rubia')