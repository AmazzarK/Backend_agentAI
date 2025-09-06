from flask import Blueprint, jsonify

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/student', methods=['GET'])
def student_dashboard():
    return jsonify({'dashboard': 'student'})

@dashboard_bp.route('/mentor', methods=['GET'])
def mentor_dashboard():
    return jsonify({'dashboard': 'mentor'})