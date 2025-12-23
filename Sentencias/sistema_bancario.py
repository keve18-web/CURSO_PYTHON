print('*** Sistema Bancario ***')

variable_salir = input('Desea salir del sistema (si/no)?: ')
respuesta = variable_salir.strip().lower() == 'si'
if not respuesta:
    print(f'Continuamos dentro del sistema')
else:
    print(f'Saliendo del sistema')