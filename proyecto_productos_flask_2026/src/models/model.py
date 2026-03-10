from src.config.mysql_connection import get_mysql_connection

class Producto:

  def leer_datos():
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto")

      datos = cursor.fetchall()
    connection.close()
    return datos