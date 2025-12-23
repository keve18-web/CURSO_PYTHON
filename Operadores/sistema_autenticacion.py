print('*** Sistema de Autenticación ***')

variable_usuario = 'keve'
variable_password = '123456'

usuario = input('Ingrese un usuario: ')
password = input('Ingrese una clave: ')

resultado = (variable_usuario.strip().lower() == usuario.strip().lower()
            and variable_password.strip().lower() == password.strip().lower())

print(f' El Usuario y Clave que ingreso son: {resultado}')