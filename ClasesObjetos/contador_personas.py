class Persona:
    # Atributo clase
    contador_personas = 0

    def __init__(self, nombre, apellido):
        # Incrementamos el valor del atributo de clase
        Persona.contador_personas += 1
        self.id = Persona.contador_personas
        self.nombre = nombre
        self.apellido = apellido

    def mostrar_persona(self):
        print(f'Persona: {self.id}, {self.nombre}, {self.apellido}')

    @staticmethod
    def get_contador_personas_estatico():
        print('Metodo estático')
        return Persona.contador_personas

    @classmethod
    def get_contador_personas_clase(cls):
        print('Metodo de clase')
        return cls.contador_personas

if __name__ == '__main__':
    print('*** Ejemplo contador de Objetos de tipo Persona')
    persona1 = Persona('Kevin','Yataco')
    persona1.mostrar_persona()

    #Segundo Objeto
    persona2 = Persona('Andrea', 'Rodriguez')
    persona2.mostrar_persona()

    #Imprimir el valor del contador de objetos de personas
    print(f'Contador objetos Persona: {Persona.contador_personas}')

    print(f'Contador objetos Persona (Static): {Persona.get_contador_personas_estatico()}')

    print(f'Contador objetos Persona (class): {Persona.get_contador_personas_clase()}')
