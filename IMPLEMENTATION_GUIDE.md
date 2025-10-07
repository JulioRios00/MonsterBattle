# Monster Battle Challenge - Implementation Guide

## Your Tasks

### 1. Implement Monster List Endpoint
**File:** `monster_controller_extended.py`
- Implement the `list_monsters()` function
- Query all monsters from the database
- Return JSON with all monster details

### 2. Implement Battle Simulation
**File:** `battles_controller_extended.py`
- Implement the `simulate_battle()` function
- Follow the battle algorithm described in the comments
- Determine first attacker based on speed (or attack if tied)
- Calculate damage each turn
- Continue until one monster's HP reaches 0

### 3. Implement Start Battle Endpoint
**File:** `battles_controller_extended.py`
- Implement the `start_battle()` function
- Get monster IDs from request
- Validate monsters exist
- Run battle simulation
- Save battle result to database
- Return battle details with winner

### 4. Implement Delete Battle Endpoint
**File:** `battles_controller_extended.py`
- Implement the `delete_battle()` function
- Find battle by ID
- Delete from database
- Return success message

### 5. Implement Tests
**Files:** `test_monster_controller_extended.py`, `test_battles_controller_extended.py`
- Complete the three test functions marked with TODO
- Follow the test structure described in the comments
- Make sure to handle database sessions correctly

### 6. Fix Import Issues
**File:** `app.py`
- Uncomment the imports for your extended controllers
- Uncomment the blueprint registrations

## Important Notes

1. **Database Sessions**: When testing, be careful with SQLAlchemy sessions. Objects created in one app context may become detached when accessed outside that context.

2. **Battle Algorithm**: Make sure to NOT modify the original monster HP values. Work with copies during simulation.

3. **Code Style**: Run `make style` to check your code follows flake8 and black standards.

4. **Coverage**: Aim for at least 80% test coverage. Run `pytest --cov=.` to check.

## Common Pitfalls to Avoid

- Don't access monster.id outside of the app context where it was created
- Remember to commit database changes
- Handle 404 errors when monsters or battles aren't found
- Follow the exact response format expected by tests
- Don't forget to register your blueprints in app.py

## Testing Your Implementation

1. Run all tests: `pytest`
2. Run with coverage: `pytest --cov=. --cov-report=term`
3. Check code style: `make style`
4. Format code: `black . --exclude=venv`

Good luck!
