from random import randint

print('***  Juego de Adivinanzas ***')

numero_secreto = randint(1,50)
contador = 0
print(numero_secreto)
while contador <10:
    opcion = int(input('Ingrese el número secreto: '))
    if opcion == numero_secreto:
        mensaje = f'Felicitaciones Acertaste...!!! el numero secreto era {numero_secreto}'
        ayuda = 'Felicidades no necesitaste una pista'
    else:
        mensaje = 'Lo siento sigue intentando'
        if opcion < numero_secreto:
            ayuda = f'El numero {opcion} es menor al numero secreto'
        else:
            ayuda = f'El numero {opcion} es mayor al numero secreto'
    contador += 1
    if contador == 10:
        mensaje = f'Disculpa llegastes al limite de intentos: {contador}'
    print(f'''
        Resulado: {mensaje}
        Ayuda: {ayuda}
        Número de intentos: {contador}
        ''')