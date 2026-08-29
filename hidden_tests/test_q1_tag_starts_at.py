from q1_tag_starts_at import tag_starts_at 

def test_tag_starts_at_hidden():
    # Beginning of string
    assert(tag_starts_at("#python #ai", "#python", 0) == True)

    # Middle of string
    assert(tag_starts_at("#python #ai", "#ai", 8) == True)

    # End of string
    assert(tag_starts_at("#python #ai", "#ai", len("#python ")) == True)

    # Tag not present at position
    assert(tag_starts_at("#python #ai", "#ai", 0) == False)

    # Empty tag should always match
    assert(tag_starts_at("#python", "", 3) == True)

    # Empty post
    assert(tag_starts_at("", "#ai", 0) == False)

    # Exact match of entire string
    assert(tag_starts_at("#ai", "#ai", 0) == True)

    # Tag longer than remaining string
    assert(tag_starts_at("#ai", "#artificialintelligence", 0) == False)

    # Case sensitivity
    assert(tag_starts_at("#Python", "#python", 0) == False)

    # Match near end
    assert(tag_starts_at("abc#tag", "#tag", 3) == True)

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