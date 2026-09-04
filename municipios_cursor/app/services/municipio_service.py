from __future__ import annotations

from ..repositories.mongo_municipio_repo import MongoMunicipioRepository
from ..repositories.mysql_municipio_repo import MySQLMunicipioRepository


class MunicipioService:
    @staticmethod
    def list_mysql():
        return MySQLMunicipioRepository.list_all()

    @staticmethod
    def create_mysql(nombre: str, departamento: str):
        if not nombre or not departamento:
            raise ValueError("nombre y departamento son obligatorios")
        return MySQLMunicipioRepository.create(nombre=nombre, departamento=departamento)

    @staticmethod
    def log_to_mongo(action: str, payload: dict):
        return MongoMunicipioRepository.insert_audit(action=action, payload=payload)

