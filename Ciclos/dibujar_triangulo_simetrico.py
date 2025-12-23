print('*** Dibujar Triángulo Simétrico ***')

numero_filas = int(input('Proporciona el número de filas: '))
for fila in range(1,numero_filas + 1):
    espacio_blanco = ' ' * (numero_filas - fila)
    asterisco = '*' * (2 * fila - 1)
    print(f'{espacio_blanco}{asterisco}')