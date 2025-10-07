from flask import Flask
from models import db
from battles_controller import battles_bp
from battles_controller_extended import battles_extended_bp
from monster_controller_extended import monster_extended_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///monster_battle.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Register the base battle controller (already implemented)
app.register_blueprint(battles_bp)

# Register your extended controllers here
app.register_blueprint(monster_extended_bp)
app.register_blueprint(battles_extended_bp)

if __name__ == "__main__":
    app.run(debug=True)
