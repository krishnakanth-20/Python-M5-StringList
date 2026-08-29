from q2_find_tag import find_tag 


def test_find_tag_hidden():
    assert(find_tag("#python #ai", "#python", 0) == 0)
    assert(find_tag("#python #ai", "#ai", 0) == 8)
    assert(find_tag("#python #ai #data", "#data", 5) == 12)
    assert(find_tag("#python #ai", "#java", 0) == -1)
    assert(find_tag("#python #ai", "#python", 1) == -1)
    assert(find_tag("#ai", "#ai", 0) == 0)
    assert(find_tag("", "#ai", 0) == -1)
    assert(find_tag("#python", "", 0) == 0)
    assert(find_tag("#Python #AI", "#ai", 0) == -1)
    assert(find_tag("#ai #python #ai", "#ai", 1) == 12)

    assert(find_tag("#python #ai #datascience", "#ai", 0) == 8)
    assert(find_tag("#python #ai #datascience", "#data", 0) == 12)
    assert(find_tag("#python #ai #datascience", "#python", 0) == 0)
    assert(find_tag("#python #ai #datascience", "#java", 0) == -1)
    assert(find_tag("#python #ai #datascience", "#ai", 9) == -1)
    assert(find_tag("", "#ai", 0) == -1)