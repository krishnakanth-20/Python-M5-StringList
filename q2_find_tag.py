""" Question 2: find_tag """
"""
Inputs: strings post and tag, and start index
Output: first index where tag occurs in post starting at start,
        or -1 if not found
"""
def tag_starts_at(post,tag,start):
    return post[start:start+len(tag)]==tag

def find_tag(post, tag, start):
    for i in range(start,len(post)):
        if tag_starts_at(post,tag,i):
            return i
    return -1


""" Test 2 """
def test_find_tag():
    print("Testing find_tag...", end='')

    assert(find_tag("#python #ai #datascience", "#ai", 0) == 8)
    assert(find_tag("#python #ai #datascience", "#data", 0) == 12)
    assert(find_tag("#python #ai #datascience", "#python", 0) == 0)
    assert(find_tag("#python #ai #datascience", "#java", 0) == -1)
    assert(find_tag("#python #ai #datascience", "#ai", 9) == -1)
    assert(find_tag("", "#ai", 0) == -1)

    print("... done!")


if __name__ == '__main__':
    test_find_tag()