from app.models.badge import Badge
from app.extensions import db

class BadgeService:
    @staticmethod
    def get_all():
        return Badge.query.all()

    @staticmethod
    def get_by_id(badge_id):
        return Badge.query.get(badge_id)

    @staticmethod
    def create(data):
        badge = Badge(**data)
        db.session.add(badge)
        db.session.commit()
        return badge

    @staticmethod
    def update(badge, data):
        for key, value in data.items():
            setattr(badge, key, value)
        db.session.commit()
        return badge

    @staticmethod
    def delete(badge):
        db.session.delete(badge)
        db.session.commit()
