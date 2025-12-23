from catalogo_peliculas.pelicula import Pelicula
from catalogo_peliculas.servicio_peliculas import ServicioPeliculas


class CatalogoPeliculas:
    def __init__(self):
        self.servicio_peliculas = ServicioPeliculas()
        self.productos = []

    def catalogo_peliculas(self):
        salir = False
        print('*** Càtalogo de Peliculas ***')
        self.servicio_peliculas.mostrar_peliculas()
        while not salir:
            try:
                opcion = self.mostrar_menu()
                salir = self.ejecutar_opcion(opcion)
            except Exception as e:
                print(f'Ocurrio un error {e}')

    def mostrar_menu(self):
        print(f'''Menu:
                    1. Agregar Pelicula
                    2. Listar Peliculas
                    3. Eliminar Càtalogo Pèlicula
                    4. Salir''')
        return int(input('Elige una opción: '))

    def ejecutar_opcion(self, opcion):
        try:
            if int(opcion) == 1:
                self.agregar_pelicula()
            elif int(opcion) == 2:
                self.servicio_peliculas.mostrar_peliculas()
            elif int(opcion) == 3:
                self.servicio_peliculas.eliminar_catalogo()
                pass
            elif int(opcion) == 4:
                print('Esta saliendo del sistema Cátalogo de Pélicula...')
                return True
            elif int(opcion) < 1:
                mensaje = print(f'Opciòn: {opcion} no es correcta')
            else:
                print(f'La opción {opcion} ingresada no esta en el sistema')
        except Exception as e:
            print(f'{mensaje},{e}')

    def agregar_pelicula(self):
        nombre = input('Nombre de la pelicula: ')
        director = input('Nombre del direc: ')
        categoria = input('Nombre de la categoria: ')
        nueva_pelicula = Pelicula(nombre, director, categoria)
        self.servicio_peliculas.agregar_pelicula(nueva_pelicula)
        print(f'Pelicula {nueva_pelicula} agregado correctamente')

    # Programa principal


if __name__ == '__main__':
    catalogoPeliculas = CatalogoPeliculas()
    catalogoPeliculas.catalogo_peliculas()