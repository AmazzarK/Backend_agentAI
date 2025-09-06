from flask import Blueprint, jsonify, request

lesson_bp = Blueprint('lesson', __name__)

@lesson_bp.route('/', methods=['GET'])
def get_lessons():
    return jsonify({'lessons': []})

@lesson_bp.route('/', methods=['POST'])
def create_lesson():
    return jsonify({'message': 'Lesson created'}), 201

@lesson_bp.route('/<int:lesson_id>', methods=['GET'])
def get_lesson(lesson_id):
    return jsonify({'lesson': {'id': lesson_id}})

@lesson_bp.route('/<int:lesson_id>', methods=['PUT'])
def update_lesson(lesson_id):
    return jsonify({'message': 'Lesson updated'})

@lesson_bp.route('/<int:lesson_id>', methods=['DELETE'])
def delete_lesson(lesson_id):
    return jsonify({'message': 'Lesson deleted'})