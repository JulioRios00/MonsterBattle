from flask import Blueprint, jsonify
from models import Monster

monster_extended_bp = Blueprint("monster_extended", __name__)


@monster_extended_bp.route("/monsters", methods=["GET"])
def list_monsters():
    """
    TODO: Implement this endpoint to list all monsters.

    Expected behavior:
    - Query all monsters from the database
    - Return a JSON response with a list of monsters
    - Each monster should include: id, name, attack, defense, hp, speed

    Expected response format:
    [
        {
            "id": 1,
            "name": "Dragon",
            "attack": 10,
            "defense": 5,
            "hp": 100,
            "speed": 8
        },
        ...
    ]
    """
    monsters = Monster.query.all()
    return jsonify(
        [
            {
                "id": monster.id,
                "name": monster.name,
                "attack": monster.attack,
                "defense": monster.defense,
                "hp": monster.hp,
                "speed": monster.speed,
            }
            for monster in monsters
        ]
    )
