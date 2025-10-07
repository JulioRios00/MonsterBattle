import pytest
from app import app, db
from models import Monster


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


def test_list_monsters(client):
    """
    Test for the GET /monsters endpoint.

    Test steps:
    1. Create some test monsters in the database
    2. Make a GET request to /monsters
    3. Assert the response status code is 200
    4. Assert the response contains the correct number of monsters
    5. Assert the monster data is correct

    Example test structure:
    - Create 2 monsters (e.g., Dragon and Goblin)
    - Call GET /monsters
    - Verify response has 2 monsters
    - Verify monster names are correct
    """
    import json

    with app.app_context():
        # Create test monsters
        dragon = Monster(name="Dragon", attack=10, defense=5, hp=100, speed=8)
        goblin = Monster(name="Goblin", attack=6, defense=3, hp=50, speed=10)
        wizard = Monster(name="Wizard", attack=12, defense=2, hp=80, speed=6)

        db.session.add(dragon)
        db.session.add(goblin)
        db.session.add(wizard)
        db.session.commit()

    # Make GET request
    response = client.get("/monsters")

    # Assertions
    assert response.status_code == 200

    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) == 3

    # Verify monster data
    monster_names = [monster["name"] for monster in data]
    assert "Dragon" in monster_names
    assert "Goblin" in monster_names
    assert "Wizard" in monster_names

    # Verify each monster has all required fields
    for monster in data:
        assert "id" in monster
        assert "name" in monster
        assert "attack" in monster
        assert "defense" in monster
        assert "hp" in monster
        assert "speed" in monster

        # Verify field types
        assert isinstance(monster["id"], int)
        assert isinstance(monster["name"], str)
        assert isinstance(monster["attack"], int)
        assert isinstance(monster["defense"], int)
        assert isinstance(monster["hp"], int)
        assert isinstance(monster["speed"], int)
