from sistema_bibliotecas.biblioteca import Biblioteca
from sistema_bibliotecas.libros import Libros

bibliotecaNacional = Biblioteca('Biblioteca Nacional')
print(f'*** Bienvenidos a la {bibliotecaNacional.nombre}')

# Definicion de libros
libro1 = Libros('Cien años de soledad','Gabriel García Márquez','Ficción')
libro2 = Libros('Don quijote de la Mancha','Miguel de Cervantes','Comedia')
libro3 = Libros('El amor en los tiempos de cólera','Gabriel García Márquez','Ficción')
libro4 = Libros('Pedro Páramo','Juan Rulfo','Ficción')
libro5 = Libros('Pantaleón y las visitadoras','Mario Vargas Llosa','Comedia')

# Agregas los libros a la biblioteca
bibliotecaNacional.agregar_libro(libro1)
bibliotecaNacional.agregar_libro(libro2)
bibliotecaNacional.agregar_libro(libro3)
bibliotecaNacional.agregar_libro(libro4)
bibliotecaNacional.agregar_libro(libro5)

# Buscar libros por autor
autor = 'Gabriel García Márquez'
print(f'\nLibros de {autor}')
bibliotecaNacional.buscar_libros_por_autor(autor)

# Buscar libros por genero
genero = 'comedia'
print(f'\nLibros de {genero}')
bibliotecaNacional.buscar_libros_por_genero(genero)

# Mostramos todos los libros
bibliotecaNacional.mostrar_todos_los_libros()

# Mostramos libro
print(f'Buscar libro')
bibliotecaNacional.mostrar_libro(libro1)