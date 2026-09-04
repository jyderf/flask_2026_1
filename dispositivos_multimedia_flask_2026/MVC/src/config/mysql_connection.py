import pymysql


def get_mysql_connection():
    """
    Crea y devuelve una conexión a la base de datos MySQL.

    - Se conecta al servidor local con el usuario `root`.
    - Usa la base de datos `dispositivos_multimedia`.
    - Configura el cursor como `DictCursor` para recibir filas como diccionarios.
    """
    return pymysql.connect(
        host="localhost",
        user="root",
        password="123",
        database="dispositivos_multimedia",
        cursorclass=pymysql.cursors.DictCursor,
    )