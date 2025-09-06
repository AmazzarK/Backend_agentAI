from app.extensions import ma
from app.models.badge import Badge

class BadgeSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Badge
        load_instance = True

badge_schema = BadgeSchema()
badges_schema = BadgeSchema(many=True)
