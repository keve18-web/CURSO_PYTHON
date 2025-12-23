print('*** Sistema Calculadora de Impuestos ***')
def calcular_impuesto(sin_impuesto,impuesto):
    pago_total = float(sin_impuesto + sin_impuesto * (impuesto / 100))
    return print(f'Pago con impuesto: {pago_total}')

pago = int(input('Proporcione pago sin impuesto: '))
con_impuesto = int(input('Proporcione el monto del impuesto: '))
calcular_impuesto(pago,con_impuesto)