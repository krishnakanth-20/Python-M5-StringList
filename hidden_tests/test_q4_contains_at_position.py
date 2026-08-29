from q4_contains_at_position import contains_at_position 


def test_contains_at_position_hidden():
    assert(contains_at_position("hello", 0, "h") == True)
    assert(contains_at_position("hello", 4, "o") == True)
    assert(contains_at_position("hello", 1, "e") == True)
    assert(contains_at_position("hello", 2, "x") == False)
    assert(contains_at_position("a", 0, "a") == True)
    assert(contains_at_position("", 0, "") == False)

    assert(contains_at_position("python", 0, "p") == True)
    assert(contains_at_position("python", 3, "h") == True)
    assert(contains_at_position("python", 2, "z") == False)
    assert(contains_at_position("banana", 1, "a") == True)
    assert(contains_at_position("banana", 4, "n") == True)
    assert(contains_at_position("", 0, "a") == False)