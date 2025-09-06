from app.extensions import ma
from app.models.activity_log import ActivityLog

class ActivityLogSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ActivityLog
        load_instance = True

activity_log_schema = ActivityLogSchema()
activity_logs_schema = ActivityLogSchema(many=True)
