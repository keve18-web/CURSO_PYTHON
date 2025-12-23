print('*** Función con Argumentos por Nombre ***')
def imprimir_persona(nombre,apellido = '', edad = 0):
    print(f'Persona: nombre = {nombre}, apellido = {apellido}, edad = {edad}')

# Primero llamamos la función pasando los argumentos de manera posicional
imprimir_persona('Kevin','Yataco',33)
# Llamar la función usando argumentos por nombre
imprimir_persona(nombre = 'Andrea', apellido = 'Rodriguez', edad = 34)
# Llamar la función usando argumentos por nombre, pero intercambiando el orden
imprimir_persona(edad = 63, apellido = 'Vera', nombre = 'Betty')
# Argumentos con valor por default
imprimir_persona(nombre = 'Sheila')
imprimir_persona(nombre = 'Kaori', apellido = 'Castillo')