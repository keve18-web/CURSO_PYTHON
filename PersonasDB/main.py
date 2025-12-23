from Controllers.Persona.Personas_Controllers import PersonaController


def main():
    controlador = PersonaController()
    print('Listar Personas')
    controlador.Listar_Personas()

    print('\nBuscar Persona')
    dato = input('Ingrese un nombre o apellido: ')
    controlador.Buscar_Persona(dato)

    print('\n Agregar a una nueva Persona')
    nombre = input('Ingrese un nombre: ')
    apellido = input('Ingrese un apellido: ')
    edad = int(input('Ingrese edad: '))
    controlador.Agregar_Persona(nombre,apellido,edad)

    print('\n Actualizar Registro de Personas')
    id = int(input('Ingrese un id: '))
    nombre = input('Ingrese un nombre: ')
    apellido = input('Ingrese un apellido: ')
    edad = int(input('Ingrese edad: '))
    controlador.Actualizar_Persona(id,nombre, apellido, edad)

    print('\n Eliminar Registro de Personas')
    id = int(input('Ingrese un id: '))
    controlador.Eliminar_Persona(id)

if __name__ == "__main__":
    main()
