import os
import json
from src.cache import load_cache, save_cache, get_cached, set_cached

CACHE_FILE = "cache.json"

def setup_function():
    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)

def test_load_empty_cache():
    assert load_cache() == {}

def test_set_and_get_cached():
    set_cached("2+2", 4)
    assert get_cached("2+2") == 4

def test_save_and_load_cache():
    save_cache({"5*5": 25})
    loaded = load_cache()
    assert loaded["5*5"] == 25