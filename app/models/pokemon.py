from app import db, ma
from datetime import datetime

class Pokemon(db.Model):

    __tablename__ = "pokemon"

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False, unique=True)

    numero = db.Column(db.Integer, unique=True, nullable=False)

    tipo = db.Column(db.String(50), nullable=False)

    hp = db.Column(db.Integer, default=45)

    ataque = db.Column(db.Integer, default=45)

    defensa = db.Column(db.Integer, default=45)

    creado_en = db.Column(db.DateTime, default=datetime.utcnow)


class PokemonSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Pokemon
        load_instance = True


pokemon_schema = PokemonSchema()

pokemons_schema = PokemonSchema(many=True)