from flask import jsonify, request

from app.models.pokemon import (
    Pokemon,
    pokemon_schema,
    pokemons_schema
)

from app import db


def listar():

    pokemons = Pokemon.query.all()

    return pokemons_schema.jsonify(pokemons)


def crear():

    datos = request.get_json()

    nuevo_pokemon = Pokemon(
        nombre=datos["nombre"],
        numero=datos["numero"],
        tipo=datos["tipo"],
        hp=datos.get("hp", 45),
        ataque=datos.get("ataque", 45),
        defensa=datos.get("defensa", 45)
    )

    db.session.add(nuevo_pokemon)

    db.session.commit()

    return pokemon_schema.jsonify(nuevo_pokemon)