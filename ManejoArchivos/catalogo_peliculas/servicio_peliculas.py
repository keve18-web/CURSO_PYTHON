import os.path

from catalogo_peliculas.pelicula import Pelicula


class ServicioPeliculas:
    NOMBRE_ARCHIVO = 'peliculas.txt'

    def __init__(self):
        self.peliculas = []
        if os.path.isfile(self.NOMBRE_ARCHIVO):
            self.peliculas = self.obtener_peliculas()
        else:
            self.cargar_peliculas_iniciales()

    def cargar_peliculas_iniciales(self):
        peliculas_iniciales = [
            Pelicula('The Avengers','Joss Whedon','Acciòn'),
            Pelicula('Avengers','Hemanos Russo', 'Acciòn'),
            Pelicula('Spider-Man', 'Sam Raimi', 'Acciòn'),
        ]
        self.peliculas.extend(peliculas_iniciales)
        self.guardar_peliculas_archivo(peliculas_iniciales)

    def guardar_peliculas_archivo(self, peliculas):
        try:
            with open(self.NOMBRE_ARCHIVO, 'a') as archivo:
                for pelicula in peliculas:
                    archivo.write(f'{pelicula.escribir_pelicula()}\n')
        except Exception as e:
            print(f'Error al guardar snacks en archivo: {e}')

    def obtener_peliculas(self):
        peliculas = []
        try:
            with open(self.NOMBRE_ARCHIVO, 'r') as archivo:
                for linea in archivo:
                    id_pelicula, nombre, director, categoria = linea.strip().split(',')
                    pelicula = Pelicula(nombre, director, categoria)
                    peliculas.append(pelicula)
        except Exception as e:
            print(f'Error al leer archivo de catalogo de peliculas: {e}')
        return peliculas

    def agregar_pelicula(self, pelicula):
        self.peliculas.append(pelicula)
        self.guardar_peliculas_archivo([pelicula])

    def mostrar_peliculas(self):
        print('--- Lista de Peliculas ---')
        for pelicula in self.peliculas:
            print(pelicula)

    def eliminar_catalogo(self):
        self.peliculas.clear()
        if os.path.isfile(self.NOMBRE_ARCHIVO):
            os.remove(self.NOMBRE_ARCHIVO)
        print('Catálogo eliminado correctamente')

    def get_peliculas(self):
        return  self.peliculas