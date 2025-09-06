from flask import Blueprint, jsonify, request, abort
from app.services.quiz_service import QuizService
from app.schemas.quiz_schema import quiz_schema, quizzes_schema

quiz_bp = Blueprint('quiz', __name__)

@quiz_bp.route('/', methods=['GET'])
def get_quizzes():
    quizzes = QuizService.get_all()
    return jsonify({'quizzes': quizzes_schema.dump(quizzes)})

@quiz_bp.route('/', methods=['POST'])
def create_quiz():
    data = request.get_json()
    quiz = QuizService.create(data)
    return quiz_schema.jsonify(quiz), 201

@quiz_bp.route('/<int:quiz_id>', methods=['GET'])
def get_quiz(quiz_id):
    quiz = QuizService.get_by_id(quiz_id)
    if not quiz:
        abort(404, description='Quiz not found')
    return quiz_schema.jsonify(quiz)

@quiz_bp.route('/<int:quiz_id>', methods=['PUT'])
def update_quiz(quiz_id):
    quiz = QuizService.get_by_id(quiz_id)
    if not quiz:
        abort(404, description='Quiz not found')
    data = request.get_json()
    quiz = QuizService.update(quiz, data)
    return quiz_schema.jsonify(quiz)

@quiz_bp.route('/<int:quiz_id>', methods=['DELETE'])
def delete_quiz(quiz_id):
    quiz = QuizService.get_by_id(quiz_id)
    if not quiz:
        abort(404, description='Quiz not found')
    QuizService.delete(quiz)
    return jsonify({'message': 'Quiz deleted'})