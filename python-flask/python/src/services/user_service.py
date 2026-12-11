import constants.data_constants as data_constants
import services.data_service as data_service
from errors.not_found_error import NotFoundError

MAX_USERS = 10

def get_users(page):
    offset = None
    if page is not None:
        try:
            page_int = int(page)
            if page_int <= 0:
                raise ValueError
            offset = (page_int - 1) * MAX_USERS
        except:
            raise ValueError('Page must be an integer greater than 0')

    return data_service.get_documents(
        data_constants.COLLECTION_USERS,
        MAX_USERS,
        offset,
        data_constants.FIELDS_USERS)

def get_user(id):
    if id is None or not isinstance(id, int):
        raise ValueError('Id must be an integer')

    filters = {data_constants.FIELD_ID: id}
    user = data_service.get_document(
        data_constants.COLLECTION_USERS,
        filters,
        data_constants.FIELDS_USERS)
    
    if user is not None:
        return user
    else:
        raise NotFoundError()

def create_user(user):
    if user is None:
        raise ValueError('User is missing')
    name = user.get('name')
    if name is None or not isinstance(name, str):
        raise ValueError('Name must be a string')
    age = user.get('age')
    if age is None or not isinstance(age, int):
        raise ValueError('Age must be an integer greater than or equal to 0')

    values = {
        data_constants.FIELD_NAME: name,
        data_constants.FIELD_AGE: age
    }
    return data_service.create_document(
        data_constants.COLLECTION_USERS,
        values,
        data_constants.FIELD_ID)

def update_user(id, user):
    if id is None or not isinstance(id, int):
        raise ValueError('Id must be an integer')
    if user is None:
        raise ValueError('User is missing')
    name = user.get('name')
    if name is None or not isinstance(name, str):
        raise ValueError('Name must be a string')
    age = user.get('age')
    if age is None or not isinstance(age, int):
        raise ValueError('Age must be an integer greater than or equal to 0')

    values = {
        data_constants.FIELD_NAME: name,
        data_constants.FIELD_AGE: age
    }
    filters = {data_constants.FIELD_ID: id}
    user = data_service.update_document(
        data_constants.COLLECTION_USERS,
        values,
        filters,
        data_constants.FIELDS_USERS)
    
    if user is not None:
        return user
    else:
        raise NotFoundError()

def delete_user(id):
    if id is None or not isinstance(id, int):
        raise ValueError('Id must be an integer')

    filters = {data_constants.FIELD_ID: id}
    data_service.delete_document(data_constants.COLLECTION_USERS, filters)