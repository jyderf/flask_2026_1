from flask import Flask
from src.controllers.dispositivo_controller import dispositivo_bp

# Aplicación principal de Flask. Aquí se configura
# la app y se registran los blueprints (módulos de rutas).
app = Flask(
    __name__,
    template_folder="src/templates"  # Carpeta donde están las plantillas HTML
)

# Registro del blueprint que maneja las rutas relacionadas
# con los dispositivos multimedia.
app.register_blueprint(dispositivo_bp)

# Punto de entrada de la aplicación cuando se ejecuta
# directamente con `python app.py`.
if __name__ == "__main__":
    app.run(debug=True)
    