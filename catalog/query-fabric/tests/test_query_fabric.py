from src.query_fabric import all_of, at_least, equals


def test_all_of():
    predicate = all_of(equals("kind", "user"), at_least("age", 18))
    assert predicate({"kind": "user", "age": 20})
    assert not predicate({"kind": "user", "age": 17})
