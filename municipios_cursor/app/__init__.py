from flask import Flask

from dotenv import load_dotenv

from .config import Config
from .controllers.api import api_bp
from .controllers.main import main_bp
from .extensions import db, migrate, mongo


def create_app(config_object: type[Config] | None = None) -> Flask:
    load_dotenv()
    app = Flask(__name__, instance_relative_config=True)

    cfg = config_object or Config
    app.config.from_object(cfg)

    db.init_app(app)
    migrate.init_app(app, db)
    mongo.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    register_error_handlers(app)
    return app


def register_error_handlers(app: Flask) -> None:
    from flask import render_template

    @app.errorhandler(404)
    def not_found(_e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(_e):
        return render_template("errors/500.html"), 500

