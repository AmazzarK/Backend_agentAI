from flask import Blueprint, jsonify, request, abort
from app.services.enrollment_service import EnrollmentService
from app.schemas.enrollment_schema import enrollment_schema, enrollments_schema

enrollment_bp = Blueprint('enrollment', __name__)

@enrollment_bp.route('/', methods=['GET'])
def get_enrollments():
    enrollments = EnrollmentService.get_all()
    return jsonify({'enrollments': enrollments_schema.dump(enrollments)})

@enrollment_bp.route('/', methods=['POST'])
def create_enrollment():
    data = enrollment_schema.load(request.get_json())
    enrollment = EnrollmentService.create(data)
    return enrollment_schema.jsonify(enrollment), 201

@enrollment_bp.route('/<int:enrollment_id>', methods=['GET'])
def get_enrollment(enrollment_id):
    enrollment = EnrollmentService.get_by_id(enrollment_id)
    if not enrollment:
        abort(404, description='Enrollment not found')
    return enrollment_schema.jsonify(enrollment)

@enrollment_bp.route('/<int:enrollment_id>', methods=['PUT'])
def update_enrollment(enrollment_id):
    enrollment = EnrollmentService.get_by_id(enrollment_id)
    if not enrollment:
        abort(404, description='Enrollment not found')
    data = enrollment_schema.load(request.get_json())
    enrollment = EnrollmentService.update(enrollment, data)
    return enrollment_schema.jsonify(enrollment)

@enrollment_bp.route('/<int:enrollment_id>', methods=['DELETE'])
def delete_enrollment(enrollment_id):
    enrollment = EnrollmentService.get_by_id(enrollment_id)
    if not enrollment:
        abort(404, description='Enrollment not found')
    EnrollmentService.delete(enrollment)
    return jsonify({'message': 'Enrollment deleted'})
