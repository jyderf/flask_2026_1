from __future__ import annotations

from dataclasses import dataclass

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from pymongo import MongoClient

db = SQLAlchemy()
migrate = Migrate()


@dataclass
class Mongo:
    client: MongoClient | None = None
    db = None

    def init_app(self, app: Flask) -> None:
        uri = app.config["MONGO_URI"]
        dbname = app.config["MONGO_DBNAME"]
        self.client = MongoClient(uri)
        self.db = self.client[dbname]


mongo = Mongo()

