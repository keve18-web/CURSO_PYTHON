print('*** Sistema de Inventario ***')
lista_productos = []
# Función agregar productos
def agregar_producto(codigo,nombre,precio):
    producto = [codigo,nombre,precio]
    print(f"✅ Producto agregado: {nombre}")
    return lista_productos.append(producto)
# Función mostrar inventario
def mostrar_inventario():
    if len(lista_productos) == 0:
        print('No hay productos registrados')
    else:
        for p in lista_productos:
            print(f'Código: {p[0]} | Nombre: {p[1]} | Precio: S/{p[2]}')
# Función buscar producto
def buscar_producto(codigo):
    for p in lista_productos:
        if p[0] == codigo:
            print(f"🔎 Producto encontrado -> Código: {p[0]} | Nombre: {p[1]} | Precio: S/ {p[2]}")
            return
        else: print("❌ Producto no encontrado.")
def salir_sistema():
    return print('Saliendo del sistema de inventario...')
if __name__ == '__main__':
    salir = False
    while not salir:
        print(f'''
        --- Menú ---
                1. Mostrar inventario
                2. Agregar nuevo producto
                3. Buscar producto por codigo
                4. Salir
        Proporciona una opción (1-4)
                ''')
        opcion = int(input('Ingrese una opción: '))
        if opcion == 1:
            mostrar_inventario()
        elif opcion == 2:
            codigo = int(input('Ingrese código: '))
            nombre = input('Ingrese nombre del producto: ').strip().upper()
            precio = float(input('Ingrese el precio del producto: '))
            agregar_producto(codigo,nombre,precio)
        elif opcion == 3:
            buscar = int(input('Ingrese código: '))
            buscar_producto(buscar)
        elif opcion == 4:
            salir_sistema()
            salir = True
        else:
            print('Opción inválida')