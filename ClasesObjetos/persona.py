# Definicion de una clase
class Persona:
    def __init__(self, nombre, apellido): #Creamos el constructor
        # Creamos los atributos de la clase
        self.nombre = nombre
        self.apellido = apellido

    def mostrar_persona(self):
        print(f'''Persona:
                Nombre: {self.nombre}
                Apellido: {self.apellido}
                ''')
#Cracion de objetos
if __name__ == '__main__':
    #Cracion del primer objeto
    personal1 = Persona('Kevin','Yataco')
    personal1.mostrar_persona()
#Creacion un segundo objeto
    #Cracion del primer objeto
    personal1 = Persona('Betty','Vera')
    personal1.mostrar_persona()