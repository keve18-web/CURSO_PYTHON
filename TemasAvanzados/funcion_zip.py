nombres = ['Juan', 'Carmen', 'Indira']
edades = [20, 30, 25]
ciudades = ['Casma', 'Chimbote', 'Trujillo']

# Combinar los elementos correspondiente usando la funcion ZIP
personas = zip(nombres, edades, ciudades)
for persona in personas:
    print(persona)