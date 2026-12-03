from src.flux_cache import FluxCache


def test_round_trip():
    cache = FluxCache()
    cache.put("a", 1)
    assert cache.get("a") == 1


def test_missing_key_default():
    cache = FluxCache()
    assert cache.get("nope", "fallback") == "fallback"
