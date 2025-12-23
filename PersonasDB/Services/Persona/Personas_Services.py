from contextlib import contextmanager

from Base_Datos.conexionBD import get_connection
from Models.Persona.Personas_Model import PersonaModelo


class PersonaService:
    @contextmanager
    def db_cursor(self):
        con = get_connection()
        cursor = con.cursor(dictionary=True)
        try:
            yield con, cursor
        finally:
            cursor.close()
            con.close()
    def Listar_Personas(self):
        try:
            with self.db_cursor() as (con, cursor):
                cursor.callproc("sp_obtener_personas")
                personas = []
                for result in cursor.stored_results():
                    for fila in result.fetchall():
                        personas.append(PersonaModelo(**fila))
                return personas
        except Exception as e:
            print(f'Ocurrio un error {e}')
            return []

    def Buscar_Personas(self, dato):
        try:
            with self.db_cursor() as (con,cursor):
                cursor.callproc("sp_buscar_personas",[dato])
                personas = []
                for result in cursor.stored_results():
                    for fila in result.fetchall():
                        personas.append(PersonaModelo(**fila))
                return  personas
        except Exception as e:
            print(f'Ocurrio un error {e}')
            return []

    def Agregar_Persona(self,nueva_persona:PersonaModelo):
        try:
            with self.db_cursor() as (con, cursor):
                cursor.callproc("sp_agregar_personas",
                                [
                                    nueva_persona.nombre,
                                    nueva_persona.apellido,
                                    nueva_persona.edad
                                ]
                                )
                con.commit()
                return f'{nueva_persona.nombre},{nueva_persona.apellido} se agrego correctamente'
        except Exception as e:
            print(f'Ocurrio un error: {e}')

    def Actualizar_Persona(self,editar_persona:PersonaModelo):
        try:
            with self.db_cursor() as (con, cursor):
                if editar_persona.id:
                    cursor.callproc("sp_modificar_personas",
                                    [
                                     editar_persona.id,
                                     editar_persona.nombre,
                                     editar_persona.apellido,
                                     editar_persona.edad
                                     ]
                                    )
                    con.commit()
                    return "El registro se actualizo correctamente"
                else:
                    print('No se pudo editar el registro')
        except Exception as e:
            print(f'Ocurrio un error: {e}')

    def Eliminar_Personas(self,id):
        try:
            with self.db_cursor() as (con, cursor):
                if id:
                    cursor.callproc("sp_eliminar_personas",[id])
                    con.commit()
                    return 'Registro de persona eliminado correctamente'
                else:
                    print(f'No se pudo eliminar el registro con ID: {id}, Consulte con el Administrador de Sistema')
        except Exception as e:
            print(f'Ocurrio un error: {e}')