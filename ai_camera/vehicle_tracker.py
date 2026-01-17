import time

last_seen = {}

def is_new_vehicle(code):
    now = time.time()

    if code not in last_seen or now - last_seen[code] > 10:
        print("CHECK NEW VEHICLE:", code)

        last_seen[code] = now
        return True

    return False
