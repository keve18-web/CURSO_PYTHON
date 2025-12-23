print('*** Sistema de Envíos ***')
# Datos establecidos
tarifa_nacional = 10
tarifa_internacional = 20
resultado = None

# Datos que se envia por el usuario
destino = input('Ingrese destino (Nacional/Internacional): ')
peso = float(input('Ingrese el peso Kg: '))

destino_final = destino.strip().lower()

if destino_final  == 'nacional':
    tarifa = tarifa_nacional
    resultado = peso * tarifa_nacional
elif destino_final  == 'internacional':
    tarifa = tarifa_internacional
    resultado = peso * tarifa_internacional
else:
    print('Destino no válido. Ingrese el valor nacional o internacional')

#Imprimimos resultados
if resultado is not None:
    print(f'''
            Destino: {destino}
            Peso Kg: {peso}
            Precio de tarifa - {destino}: {tarifa}
            Costo de envío: {resultado}
            ''')