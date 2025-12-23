print('*** Tienda en Línea ***')

monto_compra = float(input('Ingrese monto de la compra: '))
miembro_tienda = input('Es miembro de la tienda (si/no)?: ')
miembro_tienda = miembro_tienda.strip().lower()

cero = 0
cinco = 5
diez = 10

diez_porciento = monto_compra * (diez / 100)
cinco_porciento = monto_compra * (cinco / 100)
cero_porciento = monto_compra * (0 / 100)


if monto_compra >= 1000 and miembro_tienda.strip().lower() == 'si':
    print(f'''
    El monto de compra es de: S/{monto_compra}
    Es miembro de la Tienda: {miembro_tienda}
    Entonces se le aplica un descuento del {diez}%: {diez_porciento}
    Monto a pagar es de: S/{monto_compra - diez_porciento}
    ''')
elif miembro_tienda.strip().lower() == 'si':
    print(f'''
        El monto de compra es de: S/{monto_compra}
        Es miembro de la Tienda: {miembro_tienda}
        Entonces se le aplica un descuento del {cinco}%: {cinco_porciento}
        Monto a pagar es de: S/{monto_compra - cinco_porciento}
        ''')
elif monto_compra < 1000 and miembro_tienda.strip().lower() == 'no': (
    print(f'''
    El monto de compra es de: S/{monto_compra}
    Es miembro de la Tienda: {miembro_tienda}
    Entonces no se le aplica un descuento {cero}%: {cero_porciento}
    Monto a pagar es de: S/{monto_compra - cero_porciento}
    '''))