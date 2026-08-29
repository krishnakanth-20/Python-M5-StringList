""" Question 3: count_tags """
"""
Inputs: strings post and tag
Output: number of non-overlapping occurrences of tag in post
"""
def tag_start_at(post,tag,start):
    return post[start:start+len(tag)]==tag

def count_tags(post, tag):
    count=0
    i=0
    while i<len(tag):
        for c in range(len(post)-len(tag)):
            print(post[c])
            if tag_start_at(post,tag,c):
                count+=1
                i+=1
    return count
   
        

""" Test 3 """
def test_count_tags():
    print("Testing count_tags...", end='')

    assert(count_tags("#ai #python #ai", "#ai") == 2)
    assert(count_tags("#python #data #python #python", "#python") == 3)
    assert(count_tags("#python #data", "#java") == 0)
    assert(count_tags("#ai#ai#ai", "#ai") == 3)
    assert(count_tags("", "#ai") == 0)
    assert(count_tags("#python", "") == len("#python") + 1)

    print("... done!")


if __name__ == '__main__':
    test_count_tags()