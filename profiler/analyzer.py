from collections import Counter
import logging

_logger = logging.getLogger(__name__)

def bucket(ms):
    if ms < 5:
        return "FAST"
    if ms < 20:
        return "OK"
    if ms < 100:
        return "SLOW"
    if ms < 1000:
        return "VERY_SLOW"
    return "CRITICAL"

def analyze_request(queries):
    if not queries:
        return

    total_time = sum(q["time"] for q in queries)
    counter = Counter(q["sql"] for q in queries)

    # N+1 detection
    for sql, count in counter.items():
        if count > 20:
            _logger.warning(
                "[N+1] %d executions\n%s",
                count, sql
            )

    # Slow queries
    for q in queries:
        level = bucket(q["time"])
        if level in ("SLOW", "VERY_SLOW", "CRITICAL"):
            _logger.warning(
                "[%s] %.2f ms\n%s",
                level, q["time"], q["sql"]
            )

    if total_time > 200:
        _logger.warning(
            "[REQUEST] total SQL time %.2f ms (%d queries)",
            total_time, len(queries)
        )
