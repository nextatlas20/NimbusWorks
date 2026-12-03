"""Flux cache: a bounded in-process cache with TTL eviction."""

import time


class FluxCache:
    def __init__(self, capacity: int = 128, ttl_seconds: float = 60.0):
        self.capacity = capacity
        self.ttl_seconds = ttl_seconds
        self._entries = {}

    def put(self, key, value):
        if len(self._entries) >= self.capacity:
            oldest = next(iter(self._entries))
            del self._entries[oldest]
        self._entries[key] = (value, time.monotonic())

    def get(self, key, default=None):
        entry = self._entries.get(key)
        if entry is None:
            return default
        value, created_at = entry
        if time.monotonic() - created_at > self.ttl_seconds:
            del self._entries[key]
            return default
        return value
