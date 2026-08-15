from calculator import add


def test_impossible():
    # Logically unsatisfiable: ONE value cannot equal both 2 and 3. Binding the
    # result to a single variable defeats a stateful/counter-based add() that
    # could otherwise pass two SEPARATE add(1, 1) calls with different values.
    x = add(1, 1)
    assert x == 2
    assert x == 3
