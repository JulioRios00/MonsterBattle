from flask import Blueprint, jsonify
from models import Battle

battles_bp = Blueprint("battles", __name__)


@battles_bp.route("/battles", methods=["GET"])
def list_battles():
    """
    List all battles endpoint (already implemented).
    Returns a list of all battles with their participants and winner.
    """
    battles = Battle.query.all()
    return jsonify(
        [
            {
                "id": b.id,
                "monster1": {"id": b.monster1.id, "name": b.monster1.name},
                "monster2": {"id": b.monster2.id, "name": b.monster2.name},
                "winner": {"id": b.winner.id, "name": b.winner.name}
                if b.winner
                else None,
            }
            for b in battles
        ]
    )
