import threading
import uuid

_request_ctx = threading.local()

def start_request():
    _request_ctx.id = uuid.uuid4().hex
    _request_ctx.queries = []

def end_request():
    data = getattr(_request_ctx, "queries", [])
    _request_ctx.id = None
    _request_ctx.queries = []
    return data

def get_request():
    return getattr(_request_ctx, "id", None)

def add_query(data):
    if hasattr(_request_ctx, "queries"):
        _request_ctx.queries.append(data)
