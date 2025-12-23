print('*** Sistema de descuentos VIP ***')
NRO_PRODUCTOS_DESCUENTOS = 10
cantidad_productos = int(input('Cuantos productos compraste hoy?: '))
tiene_membresia = input('Tiene membresia de la tienda (si/no)?: ')
es_elegible_descuento = (cantidad_productos >= NRO_PRODUCTOS_DESCUENTOS
                         and tiene_membresia.strip().lower() == 'si')
print(f'Tienes acceso al descuento VIP?: {es_elegible_descuento}')