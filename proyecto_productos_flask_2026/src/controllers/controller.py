from flask import Blueprint, render_template, jsonify

from src.models.model import Producto

productos_c = Blueprint(
  'productos_c',__name__,template_folder='../templates'
)

@productos_c.route("/prueba")
def prueba():
  saludo = "Hola programador"
  return jsonify(saludo)

@productos_c.route("/conexion")
def obtener_datos():
  productos = Producto.leer_datos()
  #return jsonify(productos)
  return render_template("index.html",productos=productos)


