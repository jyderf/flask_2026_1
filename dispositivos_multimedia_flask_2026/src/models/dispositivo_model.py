from src.config.mysql_connection import get_mysql_connection


class DispositivoModel:
    """
    Capa de acceso a datos para la entidad Dispositivo.

    Se conecta a la base de datos MySQL y ejecuta las consultas
    relacionadas con los dispositivos multimedia.
    """

    @staticmethod
    def obtener_todos():
        """
        Devuelve todos los dispositivos con su categoría asociada.

        Realiza un JOIN entre las tablas `dispositivo` y `categoria`
        y retorna una lista de diccionarios (gracias al cursor DictCursor).
        """
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT d.iddispositivo, d.nombre, d.marca, d.precio,
                       c.nombre AS categoria
                FROM dispositivo d
                INNER JOIN categoria c ON d.idcategoria = c.idcategoria
                """
            )
            datos = cursor.fetchall()
        connection.close()
        return datos