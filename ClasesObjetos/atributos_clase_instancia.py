class Persona:
    atributo_clase = 0

    def __init__(self, atributo_instancia):
        self.atributo_instancia = atributo_instancia

#Programa principal
if __name__ == '__main__':
    print(f'*** Atributos de Clase ***')
    print(f'Atributo de Clase: {Persona.atributo_clase}')

    # Modificamos el atributo de clase
    Persona.atributo_clase = 50
    print(f'Atributo de Clase: {Persona.atributo_clase}')

    # Creamos un objeto persona1 --> no es buena practica hace esto
    persona1 = Persona(15)
    print(f'Atributo de clase desde personal1: {persona1.atributo_clase}')
    print(f'Atributo de instancia desde personal1: {persona1.atributo_instancia}')

    # Creamos un objeto persona2
    persona2 = Persona(100)
    print(f'Atributo de clase desde personal2: {persona2.atributo_clase}')
    print(f'Atributo de instancia desde personal2: {persona2.atributo_instancia}')