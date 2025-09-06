from app.extensions import ma
from app.models.quiz import Quiz

class QuizSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Quiz
        load_instance = True

quiz_schema = QuizSchema()
quizzes_schema = QuizSchema(many=True)