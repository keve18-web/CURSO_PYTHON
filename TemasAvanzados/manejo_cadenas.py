# manejo de cadenas
# Dividir una cadena split()
cadena = 'Hola Mundo'
palabras = cadena.split()
print(palabras)

# Buscar find()
cadena1 = 'Buenas tardes Kevin'
palabras1 = cadena1.find('Kevin')
print(palabras1)

# Reemplazar xon replace()
cadena2 = 'Te Odio'
palabras2 = cadena2.replace('Odio','Amo')
print(f'Nueva cadena reemplazada: {palabras2}')

# Multiplicación de cadenas
cadena = 'hola '
resultado = cadena * 5
print(f'Resultado: {resultado}')

# Strip - limpiar una cadena
cadena = '     Hola Mundo    '
cadena_limpia = cadena.strip()
print(f'Cadena limpia de caracteres al inicio y final: {cadena_limpia}')
