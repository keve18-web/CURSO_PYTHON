print(f'*** Sistema Generador de Emails ***')
nombres = input(f'Ingrese nombres: ')
apellidos = input(f'Ingrese apellidos: ')
nombre_empresa =  input(f'Ingrese nombre de empresa: ')
extension_dominio = input(f'Extensión Dominio: ')

nombres2 = nombres.strip().lower().replace(' ','.')
apellidos2 = apellidos.strip().lower().replace(' ','.')
nombre_empresa2 = nombre_empresa.lower().replace(' ','')
email = f'{nombres2}.{apellidos2}@{nombre_empresa2}.{extension_dominio.lower()}'
print(f'------------------------------------------------')
print(f'Tu nuevo Email es: {email}')
