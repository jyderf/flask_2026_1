from flask import Blueprint, render_template
from src.models.dispositivo_model import DispositivoModel
from src.models.imagen_model import ImagenModel

dispositivo_bp = Blueprint(
    'dispositivo_bp',
    __name__,
    template_folder='../templates'
)

@dispositivo_bp.route("/dispositivos")
def listar_dispositivos():

    dispositivos = DispositivoModel.obtener_todos()

    for d in dispositivos:
        d["imagenes"] = ImagenModel.obtener_por_dispositivo(d["iddispositivo"])

    return render_template(
        "dispositivos.html",
        dispositivos=dispositivos
    )