from src.config.mongo_connection import get_mongo_connection

class ImagenModel:

    @staticmethod
    def obtener_por_dispositivo(dispositivo_id):
        db = get_mongo_connection()
        imagenes = list(
            db.imagenes.find(
                {"dispositivo_id": dispositivo_id},                
            )
        )
        return imagenes