from q5_insert_multiple_elements import insert_multiple_elements 

def test_insert_multiple_elements_hidden():
    L = [1, 2, 3]
    insert_multiple_elements(L, 1, 9, 2)
    assert(L == [1, 9, 9, 2, 3])

    L = [4, 5]
    insert_multiple_elements(L, 0, 1, 3)
    assert(L == [1, 1, 1, 4, 5])

    L = [1, 2]
    insert_multiple_elements(L, 2, 7, 2)
    assert(L == [1, 2, 7, 7])

    L = [1, 2]
    insert_multiple_elements(L, 100, 8, 3)
    assert(L == [1, 2, 8, 8, 8])

    L = [1, 2, 3]
    insert_multiple_elements(L, 1, 9, 0)
    assert(L == [1, 2, 3])

    L = []
    insert_multiple_elements(L, 0, "x", 2)
    assert(L == ["x", "x"])

    L = [1, 2, 3]
    assert(insert_multiple_elements(L, 1, 99, 3) == None)
    assert(L == [1, 99, 99, 99, 2, 3])

    L = ["a", "b"]
    insert_multiple_elements(L, 0, "x", 2)
    assert(L == ["x", "x", "a", "b"])

    L = [10, 20]
    insert_multiple_elements(L, 5, 30, 2)
    assert(L == [10, 20, 30, 30])

    L = [1, 2, 3]
    insert_multiple_elements(L, 1, 0, 0)
    assert(L == [1, 2, 3])
