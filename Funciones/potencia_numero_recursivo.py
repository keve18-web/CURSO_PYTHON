print('*** Potencia de un Número usando Funciones Recursivas')
def potencia_recursivo(numero, exponente):
    if exponente == 0:
        print(f'{exponente} = 1')
        return 1
    else:
        respuesta = numero * potencia_recursivo(numero, exponente - 1 )
        print(f"{numero} = {respuesta}")
        return respuesta
numero = 5
exponente = 2
resultado = potencia_recursivo(numero, exponente)
print(f"Resultado:\n{numero} elevado a la {exponente} es: {resultado}")