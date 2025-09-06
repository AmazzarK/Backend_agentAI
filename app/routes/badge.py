from flask import Blueprint, jsonify, request, abort
from app.services.badge_service import BadgeService
from app.schemas.badge_schema import badge_schema, badges_schema

badge_bp = Blueprint('badge', __name__)

@badge_bp.route('/', methods=['GET'])
def get_badges():
    badges = BadgeService.get_all()
    return jsonify({'badges': badges_schema.dump(badges)})

@badge_bp.route('/', methods=['POST'])
def create_badge():
    data = badge_schema.load(request.get_json())
    badge = BadgeService.create(data)
    return badge_schema.jsonify(badge), 201

@badge_bp.route('/<int:badge_id>', methods=['GET'])
def get_badge(badge_id):
    badge = BadgeService.get_by_id(badge_id)
    if not badge:
        abort(404, description='Badge not found')
    return badge_schema.jsonify(badge)

@badge_bp.route('/<int:badge_id>', methods=['PUT'])
def update_badge(badge_id):
    badge = BadgeService.get_by_id(badge_id)
    if not badge:
        abort(404, description='Badge not found')
    data = badge_schema.load(request.get_json())
    badge = BadgeService.update(badge, data)
    return badge_schema.jsonify(badge)

@badge_bp.route('/<int:badge_id>', methods=['DELETE'])
def delete_badge(badge_id):
    badge = BadgeService.get_by_id(badge_id)
    if not badge:
        abort(404, description='Badge not found')
    BadgeService.delete(badge)
    return jsonify({'message': 'Badge deleted'})
