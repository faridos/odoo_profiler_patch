import time
import re
from odoo.sql_db import Cursor
from .context import add_query, get_request

_original_execute = Cursor.execute

def normalize_sql(sql):
    sql = re.sub(r"\s+", " ", sql)
    sql = re.sub(r"%s", "?", sql)
    return sql.strip()

def profile_execute(self, query, params=None):
    start = time.perf_counter()
    try:
        return _original_execute(self, query, params)
    finally:
        duration_ms = (time.perf_counter() - start) * 1000

        if get_request():
            add_query({
                "sql": normalize_sql(query),
                "time": duration_ms,
            })

Cursor.execute = profile_execute
