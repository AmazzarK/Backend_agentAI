from app.extensions import ma
from app.models.lesson import Lesson

class LessonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Lesson
        load_instance = True

lesson_schema = LessonSchema()
lessons_schema = LessonSchema(many=True)
