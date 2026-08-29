""" Question 4: contains_at_position """
"""
Inputs: string s, position index pos, and character ch
Output: True if character ch occurs at index pos in s, False otherwise
"""
def contains_at_position(s, pos, ch):
    if s=="":
        return False
    for i in range(len(s)):
        if ch!=s[pos]:
            return False
    return True


""" Test 4 """
def test_contains_at_position():
    print("Testing contains_at_position...", end='')

    assert(contains_at_position("python", 0, "p") == True)
    assert(contains_at_position("python", 3, "h") == True)
    assert(contains_at_position("python", 2, "z") == False)
    assert(contains_at_position("banana", 1, "a") == True)
    assert(contains_at_position("banana", 4, "n") == True)
    assert(contains_at_position("", 0, "a") == False)
    assert(contains_at_position("", 0, "") == False)
    
    print("... done!")


if __name__ == '__main__':
    test_contains_at_position()