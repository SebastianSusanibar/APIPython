from flask import Blueprint

from app.controllers import pokemon_controller

pokemon_bp = Blueprint("pokemon", __name__)

@pokemon_bp.route("/pokemon", methods=["GET"])
def listar_pokemon():

    return pokemon_controller.listar()