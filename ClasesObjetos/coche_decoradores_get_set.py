class Coche:
    def __init__(self, marca, modelo, color):
        self._marca = marca #Atributo publico
        self._modelo = modelo #Atributo protegido
        self._color = color #Atributo privado

    @property
    def marca(self):
        return self._marca
    @marca.setter
    def marca(self, marca):
        self._marca = marca

    @property
    def modelo(self):
        return self._modelo
    @modelo.setter
    def modelo(self, modelo):
        self._modelo = modelo

    @property
    def color(self):
        return self._color
    @color.setter
    def color(self, color):
        self._color = color

    def conducir(self):
        print(f'''Estoy manejando un coche
        Marca: {self._marca}
        Modelo: {self._modelo}
        Color: {self._color}
        ''')
if __name__ == '__main__':
    vehiculo = Coche('Nissan','Nissan','Rojo')
    vehiculo.conducir()
    vehiculo.marca = 'Tesla'
    print(f'Atributo marca vehiculo: {vehiculo.marca}')
    # Agregando nuevo atributo al objeto
    setattr(vehiculo,'nuevo_atributo','hola Kevin')
    vehiculo.conducir()
    print(f'Nuevo atributo: {vehiculo.nuevo_atributo}')
    print(f'Atributos del coche: {vehiculo.__dict__}')


