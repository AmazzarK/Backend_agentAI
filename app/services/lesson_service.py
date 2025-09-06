from app.models.lesson import Lesson
from app.extensions import db

class LessonService:
    @staticmethod
    def get_all():
        return Lesson.query.all()

    @staticmethod
    def get_by_id(lesson_id):
        return Lesson.query.get(lesson_id)

    @staticmethod
    def create(data):
        lesson = Lesson(**data)
        db.session.add(lesson)
        db.session.commit()
        return lesson

    @staticmethod
    def update(lesson, data):
        for key, value in data.items():
            setattr(lesson, key, value)
        db.session.commit()
        return lesson

    @staticmethod
    def delete(lesson):
        db.session.delete(lesson)
        db.session.commit()
