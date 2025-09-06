from flask import Blueprint, jsonify, request, abort
from app.services.activity_log_service import ActivityLogService
from app.schemas.activity_log_schema import activity_log_schema, activity_logs_schema

activity_log_bp = Blueprint('activity_log', __name__)

@activity_log_bp.route('/', methods=['GET'])
def get_logs():
    logs = ActivityLogService.get_all()
    return jsonify({'activity_logs': activity_logs_schema.dump(logs)})

@activity_log_bp.route('/', methods=['POST'])
def create_log():
    data = activity_log_schema.load(request.get_json())
    log = ActivityLogService.create(data)
    return activity_log_schema.jsonify(log), 201

@activity_log_bp.route('/<int:log_id>', methods=['GET'])
def get_log(log_id):
    log = ActivityLogService.get_by_id(log_id)
    if not log:
        abort(404, description='ActivityLog not found')
    return activity_log_schema.jsonify(log)

@activity_log_bp.route('/<int:log_id>', methods=['PUT'])
def update_log(log_id):
    log = ActivityLogService.get_by_id(log_id)
    if not log:
        abort(404, description='ActivityLog not found')
    data = activity_log_schema.load(request.get_json())
    log = ActivityLogService.update(log, data)
    return activity_log_schema.jsonify(log)

@activity_log_bp.route('/<int:log_id>', methods=['DELETE'])
def delete_log(log_id):
    log = ActivityLogService.get_by_id(log_id)
    if not log:
        abort(404, description='ActivityLog not found')
    ActivityLogService.delete(log)
    return jsonify({'message': 'ActivityLog deleted'})
