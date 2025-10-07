.PHONY: migrate_up style

migrate_up:
	python -c "from app import app, db; app.app_context().push(); db.create_all()"

style:
	flake8 . --max-line-length=79 --exclude=venv
	black --check --diff . --exclude=venv
