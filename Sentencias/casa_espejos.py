print('*** Casa de los Espejos ***')

edad = int(input('Ingrese la su edad: '))
tiene_miedo = input('Tiene miedo a la oscuridad (Si/No)?: ')

tiene_miedo = tiene_miedo.strip().lower() == 'si'
resultado_tiene_miedo = not tiene_miedo

print(f'valor tengo miedo: {tiene_miedo}')

if resultado_tiene_miedo and edad >= 10:
    print(f'''    
    Bienvenidos a la casa de los espejos
    ''')
else:
    print(f'''
    Disculpa pero te vas a asustar
    ''')