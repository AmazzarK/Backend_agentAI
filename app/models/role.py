from app.extensions import db
from sqlalchemy.orm import relationship

class Role(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), unique=True)
    users = relationship('User', backref='role')
