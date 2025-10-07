from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Monster(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    attack = db.Column(db.Integer, nullable=False)
    defense = db.Column(db.Integer, nullable=False)
    hp = db.Column(db.Integer, nullable=False)
    speed = db.Column(db.Integer, nullable=False)


class Battle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    monster1_id = db.Column(
        db.Integer,
        db.ForeignKey("monster.id"),
        nullable=False,
    )
    monster2_id = db.Column(
        db.Integer,
        db.ForeignKey("monster.id"),
        nullable=False,
    )
    winner_id = db.Column(
        db.Integer,
        db.ForeignKey("monster.id"),
        nullable=True,
    )
    monster1 = db.relationship("Monster", foreign_keys=[monster1_id])
    monster2 = db.relationship("Monster", foreign_keys=[monster2_id])
    winner = db.relationship("Monster", foreign_keys=[winner_id])
