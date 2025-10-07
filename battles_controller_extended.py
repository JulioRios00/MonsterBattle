from flask import Blueprint, jsonify, request
from models import Battle, Monster, db

battles_extended_bp = Blueprint("battles_extended", __name__)


def simulate_battle(monster1, monster2):
    """
    Implement the battle simulation logic.

    Battle Algorithm:
    1. The monster with the highest speed makes the first attack
       - If both speeds are equal, the monster with the higher attack
         goes first
    2. Calculate damage: damage = max(1, attacker.attack - defender.defense)
       - If attack <= defense, damage is 1
    3. Subtract damage from defender's HP: HP = HP - damage
    4. Switch attacker and defender
    5. Repeat until one monster's HP reaches 0
    6. Return the winner

    Args:
        monster1: First Monster object
        monster2: Second Monster object

    Returns:
        The Monster object that won the battle

    Important: Do NOT modify the original monster HP values in the database.
    Work with copies of HP values for the simulation.
    """
    # Work with copies of HP to not modify original values
    hp1 = monster1.hp
    hp2 = monster2.hp

    # Determine who attacks first
    if monster1.speed > monster2.speed:
        attacker, defender = monster1, monster2
        attacker_hp, defender_hp = hp1, hp2
    elif monster2.speed > monster1.speed:
        attacker, defender = monster2, monster1
        attacker_hp, defender_hp = hp2, hp1
    else:  # Equal speed, higher attack goes first
        if monster1.attack >= monster2.attack:
            attacker, defender = monster1, monster2
            attacker_hp, defender_hp = hp1, hp2
        else:
            attacker, defender = monster2, monster1
            attacker_hp, defender_hp = hp2, hp1

    # Battle loop
    while attacker_hp > 0 and defender_hp > 0:
        # Calculate damage
        damage = max(1, attacker.attack - defender.defense)
        defender_hp -= damage

        # Check if defender is defeated
        if defender_hp <= 0:
            return attacker

        # Swap roles for next turn
        attacker, defender = defender, attacker
        attacker_hp, defender_hp = defender_hp, attacker_hp

    # This should never be reached, but return attacker as fallback
    return attacker


@battles_extended_bp.route("/battles", methods=["POST"])
def start_battle():
    """
    Implement this endpoint to start a battle between two monsters.

    Expected behavior:
    1. Get monster1_id and monster2_id from the request JSON
    2. Query both monsters from the database
    3. Return 404 if either monster is not found
    4. Simulate the battle using the simulate_battle function
    5. Create a new Battle record with the winner
    6. Save the battle to the database
    7. Return the battle details with the winner

    Expected request format:
    {
        "monster1_id": 1,
        "monster2_id": 2
    }

    Expected response format (status 201):
    {
        "id": 1,
        "monster1": {"id": 1, "name": "Dragon"},
        "monster2": {"id": 2, "name": "Goblin"},
        "winner": {"id": 1, "name": "Dragon"}
    }
    """
    data = request.get_json()

    if not data or "monster1_id" not in data or "monster2_id" not in data:
        return (
            jsonify({"error": "monster1_id and monster2_id are required"}),
            400,
        )

    monster1 = Monster.query.get(data["monster1_id"])
    monster2 = Monster.query.get(data["monster2_id"])

    if not monster1 or not monster2:
        return jsonify({"error": "One or both monsters not found"}), 404

    if monster1.id == monster2.id:
        return jsonify({"error": "A monster cannot battle itself"}), 400

    # Simulate the battle
    winner = simulate_battle(monster1, monster2)

    # Create and save the battle record
    battle = Battle(
        monster1_id=monster1.id, monster2_id=monster2.id, winner_id=winner.id
    )
    db.session.add(battle)
    db.session.commit()

    # Return the battle result
    return (
        jsonify(
            {
                "id": battle.id,
                "monster1": {
                    "id": monster1.id,
                    "name": monster1.name,
                    "attack": monster1.attack,
                    "defense": monster1.defense,
                    "hp": monster1.hp,
                    "speed": monster1.speed,
                },
                "monster2": {
                    "id": monster2.id,
                    "name": monster2.name,
                    "attack": monster2.attack,
                    "defense": monster2.defense,
                    "hp": monster2.hp,
                    "speed": monster2.speed,
                },
                "winner": {
                    "id": winner.id,
                    "name": winner.name,
                    "attack": winner.attack,
                    "defense": winner.defense,
                    "hp": winner.hp,
                    "speed": winner.speed,
                },
            }
        ),
        201,
    )


@battles_extended_bp.route("/battles/<int:battle_id>", methods=["DELETE"])
def delete_battle(battle_id):
    """
    Implement this endpoint to delete a battle by ID.

    Expected behavior:
    1. Query the battle by battle_id
    2. Return 404 if the battle is not found
    3. Delete the battle from the database
    4. Return a success message

    Expected response format (status 200):
    {
        "message": "Battle deleted"
    }
    """
    battle = Battle.query.get(battle_id)

    if not battle:
        return jsonify({"error": "Battle not found"}), 404

    db.session.delete(battle)
    db.session.commit()

    return jsonify({"message": "Battle deleted"}), 200
