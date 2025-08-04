url_store = {}

def save_url(short_code, long_url, created_at):
    url_store[short_code] = {
        "url": long_url,
        "clicks": 0,
        "created_at": created_at
    }

def get_url(short_code):
    return url_store.get(short_code)

def increment_click(short_code):
    if short_code in url_store:
        url_store[short_code]["clicks"] += 1

def get_stats(short_code):
    return url_store.get(short_code)

