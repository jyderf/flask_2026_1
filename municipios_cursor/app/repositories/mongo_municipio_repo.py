from __future__ import annotations

from datetime import datetime, timezone

from ..extensions import mongo


class MongoMunicipioRepository:
    @staticmethod
    def audit_collection():
        if mongo.db is None:
            raise RuntimeError("Mongo DB not initialized")
        return mongo.db["municipios_audit"]

    @classmethod
    def insert_audit(cls, action: str, payload: dict) -> str:
        doc = {
            "action": action,
            "payload": payload,
            "created_at": datetime.now(timezone.utc),
        }
        res = cls.audit_collection().insert_one(doc)
        return str(res.inserted_id)

