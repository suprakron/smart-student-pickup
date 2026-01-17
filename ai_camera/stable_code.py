import re
from collections import deque

buffer = deque(maxlen=10)

def get_stable_code(raw):
    if not raw:
        return None

    digits = re.sub(r'\D', '', raw)

    if len(digits) != 5:
        return None

    buffer.append(digits)

    if buffer.count(digits) >= 5:
        buffer.clear()
        return digits

    return None
