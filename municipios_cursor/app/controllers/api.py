from flask import Blueprint, jsonify
from sqlalchemy import text

from ..extensions import db, mongo

api_bp = Blueprint("api", __name__)


@api_bp.get("/health")
def health():
    return jsonify(status="ok")


@api_bp.get("/health/db")
def health_db():
    try:
        db.session.execute(text("SELECT 1"))
        mysql_ok = True
        mysql_error = None
    except Exception as e:  # noqa: BLE001
        mysql_ok = False
        mysql_error = str(e)

    try:
        if mongo.client is None:
            raise RuntimeError("Mongo client not initialized")
        mongo.client.admin.command("ping")
        mongo_ok = True
        mongo_error = None
    except Exception as e:  # noqa: BLE001
        mongo_ok = False
        mongo_error = str(e)

    status = "ok" if mysql_ok and mongo_ok else "degraded"
    return jsonify(
        status=status,
        mysql={"ok": mysql_ok, "error": mysql_error},
        mongo={"ok": mongo_ok, "error": mongo_error},
    )

