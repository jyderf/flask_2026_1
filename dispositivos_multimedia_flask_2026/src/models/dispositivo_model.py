from src.config.mysql_connection import get_mysql_connection

class DispositivoModel:

    @staticmethod
    def obtener_todos():
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT d.iddispositivo, d.nombre, d.marca, d.precio,
                       c.nombre AS categoria
                FROM dispositivo d
                INNER JOIN categoria c ON d.idcategoria = c.idcategoria
            """)
            datos = cursor.fetchall()
        connection.close()
        return datos