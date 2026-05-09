from flask import request

from app.models.pokemon import (
    Pokemon,
    pokemon_schema,
    pokemons_schema
)

from app import db


def listar():

    pokemons = Pokemon.query.all()

    return pokemons_schema.jsonify(pokemons)


def obtener(pokemon_id):

    pokemon = Pokemon.query.get_or_404(pokemon_id)

    return pokemon_schema.jsonify(pokemon)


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


def actualizar(pokemon_id):

    pokemon = Pokemon.query.get_or_404(pokemon_id)

    datos = request.get_json()

    pokemon.nombre = datos.get(
        "nombre",
        pokemon.nombre
    )

    pokemon.numero = datos.get(
        "numero",
        pokemon.numero
    )

    pokemon.tipo = datos.get(
        "tipo",
        pokemon.tipo
    )

    pokemon.hp = datos.get(
        "hp",
        pokemon.hp
    )

    pokemon.ataque = datos.get(
        "ataque",
        pokemon.ataque
    )

    pokemon.defensa = datos.get(
        "defensa",
        pokemon.defensa
    )

    db.session.commit()

    return pokemon_schema.jsonify(pokemon)


def eliminar(pokemon_id):

    pokemon = Pokemon.query.get_or_404(pokemon_id)

    db.session.delete(pokemon)

    db.session.commit()

    return {
        "mensaje": "Pokemon eliminado"
    }