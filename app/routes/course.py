from flask import Blueprint, jsonify, request, abort
from app.services.course_service import CourseService
from app.schemas.course_schema import course_schema, courses_schema

course_bp = Blueprint('course', __name__)

@course_bp.route('/', methods=['GET'])
def get_courses():
    courses = CourseService.get_all()
    return jsonify({'courses': courses_schema.dump(courses)})

@course_bp.route('/', methods=['POST'])
def create_course():
    data = request.get_json()
    course = CourseService.create(data)
    return course_schema.jsonify(course), 201

@course_bp.route('/<int:course_id>', methods=['GET'])
def get_course(course_id):
    course = CourseService.get_by_id(course_id)
    if not course:
        abort(404, description='Course not found')
    return course_schema.jsonify(course)

@course_bp.route('/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    course = CourseService.get_by_id(course_id)
    if not course:
        abort(404, description='Course not found')
    data = request.get_json()
    course = CourseService.update(course, data)
    return course_schema.jsonify(course)

@course_bp.route('/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    course = CourseService.get_by_id(course_id)
    if not course:
        abort(404, description='Course not found')
    CourseService.delete(course)
    return jsonify({'message': 'Course deleted'})