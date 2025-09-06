from .auth import auth_bp
from .course import course_bp
from .lesson import lesson_bp
from .quiz import quiz_bp
from .ai import ai_bp
from .dashboard import dashboard_bp
from .enrollment import enrollment_bp
from .badge import badge_bp
from .activity_log import activity_log_bp

def register_blueprints(app):
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(course_bp, url_prefix='/api/courses')
    app.register_blueprint(lesson_bp, url_prefix='/api/lessons')
    app.register_blueprint(quiz_bp, url_prefix='/api/quizzes')
    app.register_blueprint(ai_bp, url_prefix='/api/ai')
    app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
    app.register_blueprint(enrollment_bp, url_prefix='/api/enrollments')
    app.register_blueprint(badge_bp, url_prefix='/api/badges')
    app.register_blueprint(activity_log_bp, url_prefix='/api/activity-logs')
