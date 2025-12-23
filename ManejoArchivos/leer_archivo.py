print('*** Leer Archivo con Python ***')

nombre_archivo = 'kevin.txt'
# Leer un archivo usando el metodo readlines
with open(nombre_archivo, 'r') as archivo:
    # Leer todas las lineas del archivo
    #print(archivo.readlines())
    lineas = archivo.readlines()
    for linea in lineas:
        print(f'{linea.strip()}')

# Leer el contenido del archivo usando read
print('\nLeyendo el contenido con el metodo read')
with open(nombre_archivo, 'r') as archivo:
    # Leer todas las lineas del archivo
    print(archivo.read().strip())
