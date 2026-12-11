import sys
from flask import Blueprint, request
import services.user_service as user_service
import models.success_responses as success_responses
import models.error_responses as error_responses
from errors.not_found_error import NotFoundError

user_bp = Blueprint('user', __name__)

def error_response(e):
    if isinstance(e, ValueError):
        return error_responses.bad_request(str(e))
    elif isinstance(e, NotFoundError):
        return error_responses.not_found()
    else:
        print('Error: ', e, file=sys.stderr)
        return error_responses.internal_server_error()

@user_bp.route('/', methods=['GET'])
def get_users():
    page = request.args.get('page')
    try:
        users = user_service.get_users(page)
        return success_responses.ok(users)
    except Exception as e:
        return error_response(e)

@user_bp.route('/<int:id>', methods=['GET'])
def get_user(id):
    try:
        user = user_service.get_user(id)
        return success_responses.ok(user)
    except Exception as e:
        return error_response(e)

@user_bp.route('/', methods=['POST'])
def create_user():
    try:
        user = user_service.create_user(request.get_json(silent=True))
        values = {'id': user['id']}
        return success_responses.created(user, 'user.get_user', values)
    except Exception as e:
        return error_response(e)

@user_bp.route('/<int:id>', methods=['PUT'])
def update_user(id):
    try:
        user = user_service.update_user(id, request.get_json(silent=True))
        return success_responses.ok(user)
    except Exception as e:
        return error_response(e)

@user_bp.route('/<int:id>', methods=['DELETE'])
def delete_user(id):
    try:
        user_service.delete_user(id)
        return success_responses.no_content()
    except Exception as e:
        return error_response(e)