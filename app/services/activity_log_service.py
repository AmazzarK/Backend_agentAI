from app.models.activity_log import ActivityLog
from app.extensions import db

class ActivityLogService:
    @staticmethod
    def get_all():
        return ActivityLog.query.all()

    @staticmethod
    def get_by_id(log_id):
        return ActivityLog.query.get(log_id)

    @staticmethod
    def create(data):
        log = ActivityLog(**data)
        db.session.add(log)
        db.session.commit()
        return log

    @staticmethod
    def update(log, data):
        for key, value in data.items():
            setattr(log, key, value)
        db.session.commit()
        return log

    @staticmethod
    def delete(log):
        db.session.delete(log)
        db.session.commit()
