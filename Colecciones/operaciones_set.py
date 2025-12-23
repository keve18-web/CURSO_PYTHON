print('*** Operaciones con Set ***')
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

union = b|a
print(f'Conjunto "a": {a}\nConjunto "b": {b}')
print(f'Resultado de la Union del conjunto "a | b": {union}')
intercepcion = a & b
print(f'Resultado de la Intercepcion del conjunto "a & b": {intercepcion}')
diferencia = a - b
print(f'Resultado de la Intercepcion del conjunto "a - b": {diferencia}')
