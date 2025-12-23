print('*** Cálculo Área y Perímetro de un Rectángulo ***')
base = float(input('Ingrese el valor de la base: '))
altura = float(input('Ingrese el valor de la altura: '))

area = base * altura
perimetro = 2 * (base + altura)

print(f'''
El area del rectángulo es: {area}
y el perímetro del rectángulo es: {perimetro}
''')