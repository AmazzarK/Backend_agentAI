from app.extensions import db
from sqlalchemy.orm import relationship

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    mentor_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    lessons = relationship('Lesson', back_populates='course')
    enrollments = relationship('Enrollment', back_populates='course')
    # ...other fields...
