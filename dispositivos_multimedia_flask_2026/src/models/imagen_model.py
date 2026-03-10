from src.config.mongo_connection import get_mongo_connection


class ImagenModel:
    """
    Capa de acceso a datos para las imágenes de dispositivos.

    Trabaja con MongoDB para consultar la colección de imágenes.
    """

    @staticmethod
    def obtener_por_dispositivo(dispositivo_id):
        """
        Obtiene todas las imágenes asociadas a un dispositivo concreto.

        :param dispositivo_id: Identificador del dispositivo (coincide con el de MySQL).
        :return: Lista de documentos de la colección `imagenes`.
        """
        db = get_mongo_connection()
        imagenes = list(
            db.imagenes.find(
                {"dispositivo_id": dispositivo_id},
            )
        )
        return imagenes