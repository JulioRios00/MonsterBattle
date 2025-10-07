# Monster Battle Coding Challenge - Practice Environment

## Overview
This is a practice environment for the Monster Battle coding challenge. The app allows monsters to battle each other based on their stats.

## Challenge Description

We have implemented almost the entire CRUD for the Battle of Monsters app and have a battle endpoint to list all battles.

### Goals
- Implement missing functionalities: endpoints to list all monsters, start a battle, and delete a battle
- Work on tests marked with TODO
- Ensure the code style check script passes

### Important Considerations
- Do NOT modify already implemented tests. If your code is implemented correctly, these tests should pass without modifications
- You will face some issues in making the app run; this is part of the challenge, and we expect you to fix them

### Battle Algorithm
For calculating the battle algorithm, take into account the flow below:
1. The monster with the highest speed makes the first attack, if both speeds are equal, the monster with the higher attack goes first
2. For calculating the damage, subtract the defense from the attack (attack - defense); the difference is the damage; if the attack is equal to or lower than the defense, the damage is 1
3. Subtract the damage from the HP (HP = HP - damage)
4. Monsters will battle in turns until one wins; all turns should be calculated in the same request; for that reason, the battle endpoint should return winner data in just one call
5. Who wins the battle is the monster who subtracted the enemy's HP to zero

## Setup

1. Create Python virtual environment:
```bash
python3 -m venv venv
```

2. Install dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

3. Run database migrations:
```bash
make migrate_up
```

4. Run the app:
```bash
python app.py
```

## Testing

Run tests:
```bash
pytest
```

Run tests with coverage:
```bash
pytest --cov=. --cov-report=term
```

## Code Style

Check code style:
```bash
make style
```

## Project Structure

- `app.py` - Main Flask application
- `models.py` - SQLAlchemy database models
- `monster_controller_extended.py` - Monster endpoints (TO BE IMPLEMENTED)
- `battles_controller_extended.py` - Battle endpoints (TO BE IMPLEMENTED)
- `battles_controller.py` - Base battle controller (already implemented)
- `test_monster_controller_extended.py` - Monster endpoint tests
- `test_battles_controller_extended.py` - Battle endpoint tests
