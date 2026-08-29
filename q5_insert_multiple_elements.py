""" Question 5: insert_multiple_elements """
"""
Inputs: list L, index i, element el, and count n
Output: destructively inserts el into L exactly n times starting at index i
        returns None
"""
def insert_multiple_elements(L, i, el, n):
    l=L.insert(i,el)
    print(l)
    for c in range(l):
        x=c[el]
        for c in range(n):
            l.insert(i,x)
    return None


""" Test 5 """
def test_insert_multiple_elements():
    print("Testing insert_multiple_elements...", end='')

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

    print("... done!")


if __name__ == '__main__':
    test_insert_multiple_elements()