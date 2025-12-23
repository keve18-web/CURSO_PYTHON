print('***  Aplicación de Salud y Fitness ***')

nombre_usuario = input('Ingrese nombre de usuario: ')
pasos_diarios = int(input('Ingrese la cantidad de pasos que hace en el dia: '))

META_PASOS_DIARIO = 10000
CALORIAS_POR_PASO = 0.04 # Valor aproximado en kilocalorias

calorias_quemadas = pasos_diarios * CALORIAS_POR_PASO
meta_alcanzada = 'SI' if pasos_diarios >= META_PASOS_DIARIO else 'NO'
print(f'''
    Nombre de usuario: {nombre_usuario.strip().upper()}
    Meta cumplida?: {meta_alcanzada}
    Calorias quemadas: {calorias_quemadas} - kcal
    Pasos que faltan para cumplir mesta: { META_PASOS_DIARIO - pasos_diarios}
     ''')
