print('*** Manejo de Excepciones ***')

def dividir(numerador, denominador):
    try:
        if denominador == 0:
            raise Exception('El denominador no puede ser 0')
        resultado = numerador / denominador
        print(f'Resultado de la division: {resultado}')
    except Exception as e:
        print(f'Ocurrio un error: {e}')
    #except ZeroDivisionError:
    #    print('Error: No se puede dividir entre cero')
    #except TypeError:
    #    print('Error: Los Operandos deben ser numericos')
    #except NameError:
    #    print('Error: Los Operandos deben ser numericos 1')
    finally:
        print(f'Terminamos de procesar la excepcion\n')

# Ejemplo
dividir(10, 2)
dividir(100, 0)
dividir(100, '0')
