print('*** Factorial de un Número con Recursividad')
def factorial_recursivo(numero):
    if numero == 0 or numero == 1:
        print(f'{numero}! = 1')
        return 1
    else:
        respuesta = numero * factorial_recursivo(numero - 1 )
        print(f"{numero}! = {respuesta}")
        return respuesta
numero = 5
respuesta = factorial_recursivo(numero)
print(f'Resultado:\nEl factorial de {numero} es {respuesta}')