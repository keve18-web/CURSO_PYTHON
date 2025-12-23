print('*** Generación Ticket de Venta ***')

precio_leche = float(input('Precio leche: '))
precio_pan = float(input('Precio Pan: '))
precio_lechuga = float(input('Precio lechuga: '))
precio_platanos = float(input('Precio plátanos: '))
desccuento = float(input('Ingrese el descuento: '))

#Cálculo del subtotal (sin impuestos)
subtotal = precio_leche + precio_pan + precio_lechuga + precio_platanos

#Cálculo de descuento
total_descuento = subtotal * (desccuento / 100)

# Subtotal con descuento
subtotal_con_descuento = subtotal - total_descuento

#Cálculo con impuesto (18%)
impuesto = subtotal * 0.18

#Cálculo con impuesto (18%) con descuento
impuesto = subtotal_con_descuento * 0.18

#Cálculo total de la compra (con impuestos)
costo_total_compra = subtotal + impuesto

#Cálculo total de la compra (con impuestos) con descuento
costo_total_compra = subtotal_con_descuento + impuesto

print(f'''
Subtotal: S/{subtotal:.2f}
Descuento: S/{total_descuento} ({desccuento}%)
Subtotal con descuento: S/{subtotal_con_descuento}
Impuesto(18%): S/{impuesto:.2f}
Costo total de la compra: S/{costo_total_compra:.2f}
''')