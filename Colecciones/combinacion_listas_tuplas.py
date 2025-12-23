print('*** Combinación de Listas y Tuplas ***')

# Definir una lista que almacena tuplas de productos

lista_productos = [
    ('P001','Camiseta',20.00),
    ('P002','Jeans',30.00),
    ('P003','Sudadera',40.00)
]
print(f'Lista Productos: {lista_productos}')

# Imprimir la información de cada producto
# y además cálculamos el precio total
precio_total = 0

for elemento in lista_productos:
    codigo, item, precio = elemento
    print(f'Desempaquetado de tuplas => codigo: {codigo}, item: {item}, precio: {precio}')
    precio_total += precio
print(f'Suma total de los productos = S/{precio_total:.2f}')