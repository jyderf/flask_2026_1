from flask import Blueprint, render_template
from src.models.dispositivo_model import DispositivoModel
from src.models.imagen_model import ImagenModel

# Blueprint que agrupa todas las rutas relacionadas con
# los dispositivos multimedia.
dispositivo_bp = Blueprint(
    'dispositivo_bp',
    __name__,
    template_folder='../templates'  # Ruta relativa a las plantillas de este módulo
)


@dispositivo_bp.route("/dispositivos")
def listar_dispositivos():
    """
    Vista que lista todos los dispositivos y sus imágenes asociadas.

    - Obtiene todos los dispositivos desde MySQL.
    - Para cada dispositivo, consulta en MongoDB las imágenes relacionadas.
    - Renderiza la plantilla HTML `dispositivos.html` pasando la lista resultante.
    """

    # Consulta a la capa de modelo para obtener todos los dispositivos.
    dispositivos = DispositivoModel.obtener_todos()

    # Para cada dispositivo, se adjunta una lista de imágenes obtenidas de MongoDB.
    for d in dispositivos:
        d["imagenes"] = ImagenModel.obtener_por_dispositivo(d["iddispositivo"])

    # Se envían los datos a la plantilla para generar la página HTML.
    return render_template(
        "dispositivos.html",
        dispositivos=dispositivos
    )