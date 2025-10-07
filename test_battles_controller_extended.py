import pytest
from app import app, db
from models import Monster, Battle


@pytest.fixture
def client():
    """
    Test fixture that creates a test client with an in-memory database.
    This is already implemented and should not be modified.
    """
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test_client() as client:
        with app.app_context():
            db.drop_all()
            db.create_all()
        yield client


def test_start_battle(client):
    """
    Test for the POST /battles endpoint.

    Test steps:
    1. Create two test monsters in the database
    2. Store their IDs for the request
    3. Make a POST request to /battles with monster IDs
    4. Assert the response status code is 201
    5. Assert the response contains a winner
    6. Assert the winner is one of the two monsters

    Example test structure:
    - Create Dragon (high stats) and Goblin (low stats)
    - POST to /battles with their IDs
    - Verify status 201
    - Verify winner is present in response
    - Verify winner name is either "Dragon" or "Goblin"

    Note: Remember to get the monster IDs after committing them
    to the database, and use those IDs outside the app context.
    """
    import json

    with app.app_context():
        # Create two test monsters
        dragon = Monster(name="Dragon", attack=10, defense=5, hp=100, speed=8)
        goblin = Monster(name="Goblin", attack=6, defense=3, hp=50, speed=10)

        db.session.add(dragon)
        db.session.add(goblin)
        db.session.commit()

        # Store IDs for use outside app context
        dragon_id = dragon.id
        goblin_id = goblin.id

    # Make POST request to start battle
    response = client.post(
        "/battles",
        data=json.dumps({"monster1_id": dragon_id, "monster2_id": goblin_id}),
        content_type="application/json",
    )

    # Assertions
    assert response.status_code == 201

    data = json.loads(response.data)
    assert "winner" in data
    assert "id" in data
    assert "monster1" in data
    assert "monster2" in data

    # Verify winner is one of the two monsters
    assert data["winner"]["name"] in ["Dragon", "Goblin"]
    assert data["winner"]["id"] in [dragon_id, goblin_id]

    # Verify monster data is complete
    assert data["monster1"]["name"] == "Dragon"
    assert data["monster2"]["name"] == "Goblin"


def test_delete_battle(client):
    """
    Test for the DELETE /battles/<id> endpoint.

    Test steps:
    1. Create two test monsters in the database
    2. Create a battle between them
    3. Store the battle ID
    4. Make a DELETE request to /battles/<battle_id>
    5. Assert the response status code is 200
    6. Verify the battle was actually deleted from the database

    Example test structure:
    - Create Dragon and Goblin
    - Create a battle with Dragon as winner
    - DELETE /battles/{battle_id}
    - Verify status 200
    - Query the database to confirm the battle is gone
    """
    import json

    with app.app_context():
        # Create two test monsters
        dragon = Monster(name="Dragon", attack=10, defense=5, hp=100, speed=8)
        goblin = Monster(name="Goblin", attack=6, defense=3, hp=50, speed=10)

        db.session.add(dragon)
        db.session.add(goblin)
        db.session.commit()

        # Create a battle
        battle = Battle(
            monster1_id=dragon.id, monster2_id=goblin.id, winner_id=dragon.id
        )
        db.session.add(battle)
        db.session.commit()

        # Store battle ID for use outside app context
        battle_id = battle.id

    # Make DELETE request
    response = client.delete(f"/battles/{battle_id}")

    # Assertions
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data["message"] == "Battle deleted"

    # Verify battle was actually deleted
    with app.app_context():
        deleted_battle = Battle.query.get(battle_id)
        assert deleted_battle is None
