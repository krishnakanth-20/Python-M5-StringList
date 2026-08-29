from q3_count_tags import count_tags 

def test_count_tags_hidden():
    assert(count_tags("#python #ai", "#ai") == 1)
    assert(count_tags("#ai #python #ai", "#ai") == 2)
    assert(count_tags("#ai#ai#ai", "#ai") == 3)
    assert(count_tags("#python #data", "#java") == 0)
    assert(count_tags("#ai #python #ai", "#ai") == 2)
    assert(count_tags("#ai", "#ai") == 1)
    assert(count_tags("", "#ai") == 0)
    assert(count_tags("#python", "") == len("#python") + 1)
    assert(count_tags("#AI #ai #Ai", "#ai") == 1)
    assert(count_tags("#ai", "#artificialintelligence") == 0)

    assert(count_tags("#ai #python #ai", "#ai") == 2)
    assert(count_tags("#python #data #python #python", "#python") == 3)
    assert(count_tags("#python #data", "#java") == 0)
    assert(count_tags("#ai#ai#ai", "#ai") == 3)
    assert(count_tags("", "#ai") == 0)
    assert(count_tags("#python", "") == len("#python") + 1)