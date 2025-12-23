class Coche:
    def __init__(self, marca, modelo, color):
        self.marca = marca #Atributo publico
        self._modelo = modelo #Atributo protegido
        self.__color = color #Atributo privado

    def conducir(self):
        print(f'''Estoy manejando un coche
        Marca: {self.marca}
        Modelo: {self._modelo}
        Color: {self.__color}
        ''')
if __name__ == '__main__':
    vehiculo = Coche('Nissan','Nissan','Rojo')
    vehiculo.conducir()
    # No deberiamos acceder a los atributos que no sean publicos
    vehiculo.marca = 'Toyota'
    vehiculo._modelo = 'Yaris' # Esto es buena practica
    vehiculo.__color = 'Plata' # Ignora la modificacion
    vehiculo._Coche__color = 'Plomo' # Es una mala practica
    vehiculo.conducir()