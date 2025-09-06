from app.models.quiz import Quiz
from app.extensions import db

class QuizService:
    @staticmethod
    def get_all():
        return Quiz.query.all()

    @staticmethod
    def get_by_id(quiz_id):
        return Quiz.query.get(quiz_id)

    @staticmethod
    def create(data):
        quiz = Quiz(**data)
        db.session.add(quiz)
        db.session.commit()
        return quiz

    @staticmethod
    def update(quiz, data):
        for key, value in data.items():
            setattr(quiz, key, value)
        db.session.commit()
        return quiz

    @staticmethod
    def delete(quiz):
        db.session.delete(quiz)
        db.session.commit()