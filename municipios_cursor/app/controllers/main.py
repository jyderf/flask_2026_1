from flask import Blueprint, redirect, render_template, request, url_for

from ..services.municipio_service import MunicipioService

main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def index():
    municipios = MunicipioService.list_mysql()
    return render_template("index.html", municipios=municipios)


@main_bp.get("/municipios")
def municipios_list():
    municipios = MunicipioService.list_mysql()
    return render_template("municipios/list.html", municipios=municipios)


@main_bp.route("/municipios/crear", methods=["GET", "POST"])
def municipios_create():
    if request.method == "POST":
        nombre = (request.form.get("nombre") or "").strip()
        departamento = (request.form.get("departamento") or "").strip()

        MunicipioService.create_mysql(nombre=nombre, departamento=departamento)
        MunicipioService.log_to_mongo(action="create", payload={"nombre": nombre, "departamento": departamento})

        return redirect(url_for("main.municipios_list"))

    return render_template("municipios/create.html")

