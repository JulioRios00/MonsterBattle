# create_tables.py
"""
This script creates all database tables for the Monster Battle app.
Run: python3 create_tables.py
"""
from app import app
from models import db

with app.app_context():
    db.create_all()
    print("All tables created.")
