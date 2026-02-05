from odoo.http import Root
from .context import start_request, end_request
import logging

_logger = logging.getLogger(__name__)

_original_dispatch = Root.dispatch

def dispatch(self, *args, **kwargs):
    start_request()
    try:
        return _original_dispatch(self, *args, **kwargs)
    finally:
        queries = end_request()
        analyze_request(queries)

Root.dispatch = dispatch
