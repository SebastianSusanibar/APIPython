from flask import jsonify
from app.models.pokemon import Pokemon

def listar():

    pokemons = Pokemon.query.all()

    resultado = []

    for pokemon in pokemons:

        resultado.append({
            "id": pokemon.id,
            "nombre": pokemon.nombre,
            "numero": pokemon.numero,
            "tipo": pokemon.tipo
        })

    return jsonify(resultado)