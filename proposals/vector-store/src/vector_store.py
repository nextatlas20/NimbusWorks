"""Vector store: append-only storage for dense embedding vectors."""


class VectorStore:
    def __init__(self):
        self._vectors = {}

    def add(self, key, vector):
        self._vectors[key] = list(vector)

    def get(self, key):
        return self._vectors.get(key)

    def size(self):
        return len(self._vectors)
