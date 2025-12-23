print('*** Creación y Validación de Password')

salir = False
while not salir:
    password = input('Ingrese una clave (Min. 6 caracteres): ')
    if len(password) >= 6:
        mensaje = 'Password Válido'
        salir = True
    else: mensaje = 'Password no cumple con el minimo de caracteres...'
    print(f'Resultado del sistema: {mensaje}')