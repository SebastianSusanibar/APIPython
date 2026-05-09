from flask import Blueprint

from app.controllers import pokemon_controller

pokemon_bp = Blueprint("pokemon", __name__)


@pokemon_bp.route("/pokemon", methods=["GET"])
def listar_pokemon():

    return pokemon_controller.listar()


@pokemon_bp.route("/pokemon/<int:pokemon_id>", methods=["GET"])
def obtener_pokemon(pokemon_id):

    return pokemon_controller.obtener(pokemon_id)


@pokemon_bp.route("/pokemon", methods=["POST"])
def crear_pokemon():

    return pokemon_controller.crear()


@pokemon_bp.route("/pokemon/<int:pokemon_id>", methods=["PUT"])
def actualizar_pokemon(pokemon_id):

    return pokemon_controller.actualizar(pokemon_id)


@pokemon_bp.route("/pokemon/<int:pokemon_id>", methods=["DELETE"])
def eliminar_pokemon(pokemon_id):

    return pokemon_controller.eliminar(pokemon_id)