from contextlib import contextmanager

from Base_Datos.conexionBD import get_connection
from Models.Cliente.Cliente_Models import ClienteModelo


class ClienteService:
    @contextmanager
    def db_cursor(self):
        con = get_connection()
        cursor = con.cursor(dictionary=True)
        try:
            yield con, cursor
        finally:
            cursor.close()
            con.close()

    def Listar_Clientes(self):
        try:
            with self.db_cursor() as (con, cursor):
                cursor.callproc("sp_listar_clientes")
                clientes = []
                for result in cursor.stored_results():
                    for fila in result.fetchall():
                        clientes.append(ClienteModelo(**fila))
                return clientes
        except Exception as e:
            print(f'Ocurrio un error {e}')
            return []

    def Buscar_Clientes(self, dato):
        try:
            with self.db_cursor() as (con, cursor):
                cursor.callproc("sp_buscar_clientes", [dato])
                clientes = []
                for result in cursor.stored_results():
                    for fila in result.fetchall():
                        clientes.append(ClienteModelo(**fila))
                return clientes
        except Exception as e:
            print(f'Ocurrio un error {e}')
            return []

    def Agregar_Clientes(self, nuevo_cliente: ClienteModelo):
        try:
            with self.db_cursor() as (con, cursor):
                cursor.callproc("sp_agregar_clientes",
                                [
                                    nuevo_cliente.nombre,
                                    nuevo_cliente.apellido,
                                    nuevo_cliente.membresia
                                ]
                                )
                con.commit()
                return f'{nuevo_cliente.nombre},{nuevo_cliente.apellido} se agrego correctamente'
        except Exception as e:
            print(f'Ocurrio un error: {e}')

    def Actualizar_Clientes(self, editar_cliente: ClienteModelo):
        try:
            with self.db_cursor() as (con, cursor):
                if editar_cliente.id:
                    cursor.callproc("sp_modificar_clientes",
                                    [
                                        editar_cliente.id,
                                        editar_cliente.nombre,
                                        editar_cliente.apellido,
                                        editar_cliente.membresia
                                    ]
                                    )
                    con.commit()
                    return "El registro se actualizo correctamente"
                else:
                    print('No se pudo editar el registro')
        except Exception as e:
            print(f'Ocurrio un error: {e}')

    def Eliminar_Clientes(self, id):
        try:
            with self.db_cursor() as (con, cursor):
                if id:
                    cursor.callproc("sp_eliminar_clientes", [id])
                    con.commit()
                    return 'Registro de cliente eliminado correctamente'
                else:
                    print(f'No se pudo eliminar el registro con ID: {id}, Consulte con el Administrador de Sistema')
        except Exception as e:
            print(f'Ocurrio un error: {e}')