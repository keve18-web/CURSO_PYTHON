VALOR_MINIMO = 0
VALOR_MAXIMO = 5

dato = int(input('Proporcione un dato entero: '))

# Revisamos si está dentro de rango
esta_dentro_rango =  dato >= VALOR_MINIMO and dato <= VALOR_MAXIMO
print(f'Valor dentro de rango (entre 0 y 5)?: {esta_dentro_rango}')