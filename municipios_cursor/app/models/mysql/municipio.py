from ...extensions import db


class Municipio(db.Model):
    __tablename__ = "municipios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    departamento = db.Column(db.String(120), nullable=False)

    def __repr__(self) -> str:
        return f"<Municipio id={self.id} nombre={self.nombre!r}>"

