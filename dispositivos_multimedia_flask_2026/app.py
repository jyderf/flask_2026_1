from flask import Flask
from src.controllers.dispositivo_controller import dispositivo_bp

app = Flask(__name__,
            template_folder="src/templates")

app.register_blueprint(dispositivo_bp)

if __name__ == "__main__":
    app.run(debug=True)