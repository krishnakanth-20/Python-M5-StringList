""" Question 1: tag_starts_at """
"""
Inputs: strings post and tag, and start index
Output: True if tag begins at the specified index in post,
        False otherwise
"""
def tag_starts_at(post, tag, start):
    return post[start:start+len(tag)]==tag


""" Test 1 """
def test_tag_starts_at():
    print("Testing tag_starts_at...", end='')

    assert(tag_starts_at("#python #ai #datascience",
                         "#python", 0) == True)

    assert(tag_starts_at("#python #ai #datascience",
                         "#ai", 8) == True)

    assert(tag_starts_at("#python #ai #datascience",
                         "#data", 12) == True)

    assert(tag_starts_at("#python #ai #datascience",
                         "#java", 0) == False)

    assert(tag_starts_at("#python #ai #datascience",
                         "", 5) == True)

    assert(tag_starts_at("", "#python", 0) == False)

    print("... done!")


if __name__ == '__main__':
    test_tag_starts_at()