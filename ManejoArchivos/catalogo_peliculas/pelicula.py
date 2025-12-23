class Pelicula:
    contador_pelicula = 0
    def __init__(self, nombre = '', director = '', categoria = ''):
        Pelicula.contador_pelicula += 1
        self.id_pelicula = Pelicula.contador_pelicula
        self._nombre = nombre
        self._director = director
        self._categoria = categoria

    def __str__(self):
        return (f'Pelicula: id_pelicula = {self.id_pelicula}, nombre = {self._nombre},'
                f'director = {self._director}, categoria = {self._categoria}')

    def escribir_pelicula(self):
        return f'{self.id_pelicula},{self._nombre}, {self._director}, {self._categoria}'