from app.models.course import Course
from app.extensions import db

class CourseService:
    @staticmethod
    def get_all():
        return Course.query.all()

    @staticmethod
    def get_by_id(course_id):
        return Course.query.get(course_id)

    @staticmethod
    def create(data):
        course = Course(**data)
        db.session.add(course)
        db.session.commit()
        return course

    @staticmethod
    def update(course, data):
        for key, value in data.items():
            setattr(course, key, value)
        db.session.commit()
        return course

    @staticmethod
    def delete(course):
        db.session.delete(course)
        db.session.commit()