from src.vector_store import VectorStore


def test_add_and_get():
    store = VectorStore()
    store.add("a", [1.0, 2.0])
    assert store.get("a") == [1.0, 2.0]


def test_size():
    store = VectorStore()
    store.add("a", [1.0])
    store.add("b", [2.0])
    assert store.size() == 2
