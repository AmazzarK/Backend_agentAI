from app.extensions import db
from sqlalchemy.orm import relationship

class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'))
    progress = db.Column(db.Float, default=0.0)
    student = relationship('User', back_populates='enrollments')
    course = relationship('Course', back_populates='enrollments')
