print('*** Argumentos Variables ***')
def superheroe_superpoderes(superheroe, nombre, *args):
    print(f'Superheroe: {superheroe} - {nombre} - {args}')
    # Iteramos los superpoderes
    for superpoder in args:
        print(f'\tSuperpoder: {superpoder}')
# Llamar la función
superheroe_superpoderes('Iron Man', 'Tony Star','Rayo Lasér', 'Inventor')
superheroe_superpoderes('Capitan America', 'Steve Roger','Super Humano', 'Fuerza')
