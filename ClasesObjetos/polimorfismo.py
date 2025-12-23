# Polimorfismo
class Animal:
    def hacer_sonido(self):
        print('Hago un pitido')

class Perro(Animal):
    def hacer_sonido(self):
        print('Puedo ladrar')

class Gato(Animal):
    def hacer_sonido(self):
        print('Puedo maullar')

# Funcion polimorfica
def hacer_sonido_animal(animal):
    return animal.hacer_sonido()

print('*** Ejemplo Polimorfismo ***')
print('Clase Padre Animal: ')
animal1 = Animal()
hacer_sonido_animal(animal1)

print(f'\n soy un perro')
animal1 = Perro()
hacer_sonido_animal(animal1)

print(f'\n Soy un gato')
animal1 = Gato()
hacer_sonido_animal(animal1)