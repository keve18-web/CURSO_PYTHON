print('*** Suma con Argumentos Variables ***')
# Funcion sumar que acepta argumentos variables
def sumar(*args):
    args = sum(args)
    return args
resultado = sumar(1,5,4)
print(f'Resultado: {resultado}')