from http import HTTPStatus
from flask import jsonify, url_for

def ok(body):
    return jsonify(body), HTTPStatus.OK

def created(body, endpoint=None, values=None):
    headers = {}
    if endpoint is not None:
        if values is not None:
            url = url_for(endpoint, **values)
        else:
            url = url_for(endpoint)
        headers = {'Location': url}
    return jsonify(body), HTTPStatus.CREATED, headers

def no_content():
    return '', HTTPStatus.NO_CONTENT