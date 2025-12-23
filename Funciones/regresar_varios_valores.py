print('*** Regresar una Tupla de Valores desde una Función ***')
# Definición de la función
def persona_mayuscula(nombre, apellido, edad):
    print(f'Esta función regrese varios valores (Tupla)')
    return nombre.upper(), apellido.upper(), edad
# Programa principal
nombre, apellido, edad = persona_mayuscula('Sandra', 'Jimenez', 34)
print(f'Resultado Persona: nombre = {nombre}, apellido = {apellido}, edad = {edad}')