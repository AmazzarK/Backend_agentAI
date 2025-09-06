from app.extensions import db
from sqlalchemy.orm import relationship

class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lesson.id'))
    questions = db.Column(db.JSON)
    # ...other fields...
