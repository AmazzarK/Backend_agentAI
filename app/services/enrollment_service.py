from app.models.enrollment import Enrollment
from app.extensions import db

class EnrollmentService:
    @staticmethod
    def get_all():
        return Enrollment.query.all()

    @staticmethod
    def get_by_id(enrollment_id):
        return Enrollment.query.get(enrollment_id)

    @staticmethod
    def create(data):
        enrollment = Enrollment(**data)
        db.session.add(enrollment)
        db.session.commit()
        return enrollment

    @staticmethod
    def update(enrollment, data):
        for key, value in data.items():
            setattr(enrollment, key, value)
        db.session.commit()
        return enrollment

    @staticmethod
    def delete(enrollment):
        db.session.delete(enrollment)
        db.session.commit()
