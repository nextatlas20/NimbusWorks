"""Query fabric: compose declarative filters into one predicate."""


def equals(field, value):
    return lambda record: record.get(field) == value


def at_least(field, value):
    return lambda record: record.get(field, 0) >= value


def all_of(*predicates):
    return lambda record: all(predicate(record) for predicate in predicates)


def any_of(*predicates):
    return lambda record: any(predicate(record) for predicate in predicates)
