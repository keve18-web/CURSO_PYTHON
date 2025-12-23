print('*** Función Par ***')
# Función para saber si un número es par
def es_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False
# Llamamos a la función
if __name__ == '__main__':
    numero = int(input('Proporciona un valor numérico: '))
    print(f'Resultado: {es_par(numero)}')