from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from functools import wraps
from flask import abort

def role_required(role_name):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            identity = get_jwt_identity()
            if not identity or identity.get('role') != role_name:
                abort(403, 'Insufficient permissions')
            return fn(*args, **kwargs)
        return wrapper
    return decorator
