import json
import os

CACHE_FILE = "cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f)

def get_cached(expression):
    cache = load_cache()
    return cache.get(expression)

def set_cached(expression, result):
    cache = load_cache()
    cache[expression] = result
    save_cache(cache)