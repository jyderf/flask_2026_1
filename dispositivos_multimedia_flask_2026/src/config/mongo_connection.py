from pymongo import MongoClient


def get_mongo_connection():
    """
    Crea y devuelve una conexión a la base de datos de MongoDB.

    La conexión apunta al servidor local y selecciona la base de datos
    `imagenes_dispositivos_multimedia`, donde se almacena la colección
    de imágenes de los dispositivos.
    """
    client = MongoClient("mongodb://localhost:27017/")
    db = client["imagenes_dispositivos_multimedia"]
    return db