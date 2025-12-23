print('*** Anexar información Archivo ***')

nombre_archivo = 'kevin.txt'
lista = ['Andrea', 'Ana', 'Betty']
with open(nombre_archivo, 'a') as archivo:
     archivo.write(f'\nAnexando informacion...\n')
     archivo.write(f'{lista.__str__()}')

print(f'Se ha anexado informacion al archivo: {nombre_archivo}')
