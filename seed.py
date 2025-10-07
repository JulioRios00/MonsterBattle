# seed.py
"""
This script populates the Monster Battle database with sample monsters
and battles.
Run: python3 seed.py
"""
from app import app
from models import db, Monster, Battle

with app.app_context():
    # Clear existing data
    Battle.query.delete()
    Monster.query.delete()
    db.session.commit()

    # Add sample monsters
    monsters = [
        Monster(name="Draco", attack=80, defense=60, hp=120, speed=50),
        Monster(name="Hydra", attack=70, defense=75, hp=110, speed=40),
        Monster(name="Golem", attack=60, defense=90, hp=130, speed=30),
        Monster(name="Phoenix", attack=85, defense=55, hp=100, speed=70),
    ]
    db.session.add_all(monsters)
    db.session.commit()

    # Add sample battles
    battle1 = Battle(
        monster1_id=monsters[0].id,
        monster2_id=monsters[1].id,
        winner_id=monsters[0].id,
    )
    battle2 = Battle(
        monster1_id=monsters[2].id,
        monster2_id=monsters[3].id,
        winner_id=monsters[3].id,
    )
    db.session.add_all([battle1, battle2])
    db.session.commit()

    print("Database seeded with sample monsters and battles.")
