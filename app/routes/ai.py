from flask import Blueprint, jsonify, request

ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/generate-quiz', methods=['POST'])
def generate_quiz():
    return jsonify({'quiz': 'AI generated quiz'})

@ai_bp.route('/summarize', methods=['POST'])
def summarize():
    return jsonify({'summary': 'AI summary'})

@ai_bp.route('/explain', methods=['POST'])
def explain():
    return jsonify({'explanation': 'AI explanation'})