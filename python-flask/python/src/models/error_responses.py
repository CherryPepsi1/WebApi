from http import HTTPStatus
from flask import jsonify

class ErrorResponse():
    def __init__(self, error, message=None):
        self.error = error
        self.message = message
    
    def to_dict(self):
        res = {'error': self.error}
        if self.message is not None:
            res['message'] = self.message
        return res

def bad_request(message=None):
    if message is None:
        res = ErrorResponse(HTTPStatus.BAD_REQUEST.phrase)
    else:
        res = ErrorResponse(HTTPStatus.BAD_REQUEST.phrase, message)
    return jsonify(res.to_dict()), HTTPStatus.BAD_REQUEST

def not_found(message=None):
    if message is None:
        res = ErrorResponse(HTTPStatus.NOT_FOUND.phrase)
    else:
        res = ErrorResponse(HTTPStatus.NOT_FOUND.phrase, message)
    return jsonify(res.to_dict()), HTTPStatus.NOT_FOUND

def internal_server_error(message=None):
    if message is None:
        res = ErrorResponse(HTTPStatus.INTERNAL_SERVER_ERROR.phrase)
    else:
        res = ErrorResponse(HTTPStatus.INTERNAL_SERVER_ERROR.phrase, message)
    return jsonify(res.to_dict()), HTTPStatus.INTERNAL_SERVER_ERROR