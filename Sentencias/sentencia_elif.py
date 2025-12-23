print('*** Sentencia ELIF ***')

edad = int(input('Ingrese una Edad: '))
if edad >= 18:
    print('Eres mayor de edad')
elif 13 <= edad < 18:
    print('Eres un adolescente')
else: print('Eres un niño')