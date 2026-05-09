from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from app.config import config

db = SQLAlchemy()
ma = Marshmallow()

def create_app(env="development"):

    app = Flask(__name__)

    app.config.from_object(config[env])

    db.init_app(app)
    ma.init_app(app)

    return app