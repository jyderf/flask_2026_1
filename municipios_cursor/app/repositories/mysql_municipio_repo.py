from __future__ import annotations

from ..extensions import db
from ..models.mysql.municipio import Municipio


class MySQLMunicipioRepository:
    @staticmethod
    def list_all() -> list[Municipio]:
        return Municipio.query.order_by(Municipio.id.desc()).all()

    @staticmethod
    def create(nombre: str, departamento: str) -> Municipio:
        municipio = Municipio(nombre=nombre, departamento=departamento)
        db.session.add(municipio)
        db.session.commit()
        return municipio

