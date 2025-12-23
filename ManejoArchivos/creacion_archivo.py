# Crear un archivo
nombre_archivo = 'kevin.txt'

# Abrir el archivo en modo escritura ('w')
with open(nombre_archivo,'w') as archivo: # uso del with para abrir el archivo y no llamar a la funsion close()
    archivo.write('print("Prueba de Creacion de archivo")')
    archivo.write('\nprint("Hola Mundo")')
    archivo.write('\nprint("Esta bacano")')


#archivo = open(nombre_archivo,'w')
#archivo.write('print("Prueba de Creacion de archivo")')
#archivo.write('\nprint("Hola Mundo")')
#archivo.close()

print(f'Se creo el archivo: {nombre_archivo}')