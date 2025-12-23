print('*** Gestión de Inventario ***')
LISTA_PRODUCTO = ['gaseosa', 'arroz', 'fideo', 'leche']
DETALLE_GENERAL = []
cantidad_producto = int(input('Ingrese cantidad de producto a registrar: '))
for _ in range(cantidad_producto):
    nombre_producto = input('Ingrese producto: ').strip().lower()
    if nombre_producto in LISTA_PRODUCTO:
        codigo = int(input('Ingrese código: '))
        nombre = input('Ingrese nombre del producto: ').strip().upper()
        precio = float(input('Ingrese el precio del producto: '))
        cantidad = float(input('Ingrese cantidad del producto: '))
        detalle_producto = {
            'id': codigo,
            'nombre': nombre,
            'precio': precio,
            'cantidad': cantidad,
            'tipo': nombre_producto
        }
        DETALLE_GENERAL.append(detalle_producto)
    else: print(f'El producto "{nombre_producto}" no está permitido en la lista.')
print(f'resultado: {DETALLE_GENERAL}')
print('=============== Detalle de inventario de los Productos ===============')
for detalle in DETALLE_GENERAL:
    print(f'''
            Producto: {detalle['tipo']}
            ID: {detalle['id']},
            Nombre Producto: {detalle['nombre']},
            Precio: {detalle['precio']},
            Cantidad: {detalle['cantidad']}
            ''')