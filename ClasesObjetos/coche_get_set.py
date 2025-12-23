class Coche:
    def __init__(self, marca, modelo, color):
        self._marca = marca
        self._modelo = modelo
        self._color = color

    def get_marca(self):
        return self._marca
    def set_marca(self, marca):
        self._marca = marca

    def get_modelo(self):
        return self._modelo
    def set_modelo(self, modelo):
        self._modelo = modelo

    def get_color(self):
        return self._color
    def set_color(self, color):
        self._color = color

    def conducir(self):
        print(f'''Estoy manejando un coche
        Marca: {self.get_marca()}
        Modelo: {self.get_modelo()}
        Color: {self.get_color()}
        ''')
if __name__ == '__main__':
    vehiculo = Coche('Nissan','Nissan','Rojo')
    vehiculo.conducir()

    vehiculo.set_marca('Toyota')
    vehiculo.set_modelo('Yaris')
    vehiculo.set_color('Plata')
    vehiculo.conducir()