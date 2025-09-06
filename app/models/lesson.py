from app.extensions import db
from sqlalchemy.orm import relationship

class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'))
    course = relationship('Course', back_populates='lessons')
    # ...other fields...
