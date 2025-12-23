print('*** Sistema de Autenticación ***')

# datos establecidos
USUARIO = 'KEVIN'
CLAVE = '123456'

usuario = input('Ingrese su usuario: ')
password = input('Ingrese su clave: ')

comparar_usuario = usuario.strip().upper() == USUARIO
comparar_password = password.strip().upper() == CLAVE
respuesta = None

if comparar_usuario and comparar_password:
    respuesta = 'Bienvenido al Sistema'
elif not comparar_usuario:
    respuesta = 'Usuario Inválido'
elif not comparar_password:
    respuesta = 'Clave Inválido'
elif not comparar_usuario and not comparar_password:
    respuesta = 'Usuario y Clave Inválido'

#Imprimimos resultados
if respuesta is not None:
    print(f'Respuesta del sistema: {respuesta}')