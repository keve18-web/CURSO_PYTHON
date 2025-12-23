print('*** Obtener Coordenadas ***')
def obtener_coordenadas():
    x, y, z = 10, 20, 30
    return x, y, z
# Llamar la función
resultado = obtener_coordenadas()
print(resultado)

# unpacking de la tupla
x1, y1, z1 = resultado
print(f'Coordenadas x = {x1}, y = {y1}, z = {z1} ')