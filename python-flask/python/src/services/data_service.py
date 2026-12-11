import atexit
import os
import sys
from pymongo import MongoClient, ReturnDocument
from errors.data_error import DataError

CONNECTION_STRING = 'mongodb://{0}:{1}@{2}:{3}'

_client = None

def _initialize():
    global _client
    try:
        print('Opening database connection')
        _client = MongoClient(CONNECTION_STRING.format(
            os.environ['DATABASE_USER'],
            os.environ['DATABASE_PASSWORD'],
            os.environ['DATABASE_HOST'],
            os.environ['DATABASE_PORT']
        ))
        _client.admin.command('ping')
    except Exception as e:
        print('Failed to open database connection: ', e, file=sys.stderr)

def _finalize():
    global _client
    try:
        print('Closing database connection')
        _client.close()
    except Exception as e:
        print('Failed to close database connection: ', e, file=sys.stderr)

def _get_db():
    global _client
    try:
        if _client is None:
            _initialize()
        return _client[os.environ['DATABASE_NAME']]
    except Exception as e:
        print('Failed to get database connection: ', e, file=sys.stderr)
        raise DataError('Database connection error')

def _get_next_sequence(db, collection):
    counter = db.counters.find_one_and_update(
        {'_id': collection},
        {'$inc': {'seq': 1}},
        upsert=True,
        return_document=ReturnDocument.AFTER)
    return counter['seq']

def get_documents(collection, count, offset=None, fields=None):
    db = _get_db()
    try:
        if fields is None:
            cursor = db[collection].find()
        else:
            cursor = db[collection].find(projection=fields)
        if offset is not None:
            cursor.skip(offset)
        return cursor.to_list(length=count)
    except Exception as e:
        print('Failed to get documents: ', e, file=sys.stderr)
        raise DataError('Database operation failed') from e

def get_document(collection, filters, fields=None):
    db = _get_db()
    try:
        if fields is None:
            return db[collection].find_one(filters)
        return db[collection].find_one(filters, projection=fields)
    except Exception as e:
        print('Failed to get document: ', e, file=sys.stderr)
        raise DataError('Database operation failed') from e

def create_document(collection, values, field_id=None):
    if values is None or not isinstance(values, dict):
        raise DataError('Values cannot be null or empty')

    db = _get_db()
    try:
        if field_id is not None:
            id = _get_next_sequence(db, collection)
            values[field_id] = id
        db[collection].insert_one(values.copy())
        return values
    except Exception as e:
        print('Failed to create document: ', e, file=sys.stderr)
        raise DataError('Database operation failed') from e

def update_document(collection, values, filters, fields=None):
    if values is None or not isinstance(values, dict):
        raise DataError('Values cannot be null or empty')

    db = _get_db()
    try:
        if fields is None:
            result = db[collection].update_one(filters, {'$set': values})
            return result.modified_count
        return db[collection].find_one_and_update(
            filters,
            {'$set': values},
            projection=fields,
            return_document=ReturnDocument.AFTER)
    except Exception as e:
        print('Failed to update document: ', e, file=sys.stderr)
        raise DataError('Database operation failed') from e

def delete_document(collection, filters):
    db = _get_db()
    try:
        result = db[collection].delete_one(filters)
        return result.deleted_count
    except Exception as e:
        print('Failed to delete document: ', e, file=sys.stderr)
        raise DataError('Database operation failed') from e

@atexit.register 
def _exit():
    _finalize()