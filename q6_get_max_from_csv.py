""" Question 6: get_max_from_csv """
"""
Inputs: CSV string and header string
Output: largest numeric value in specified column,
        or None if invalid
"""
def row_lst(s):
    stu_row=s.strip()
    stu_split=stu_row.split()
    for c in stu_split:
        if c.isdigit():
            stu_split[c]=int[stu_split[c]]
        else:
            stu_split[c]

def csv_to_lst(s):
    x=s.strip()
    y=x.splitlines()
    

def get_max_from_csv(csv_string, header):

    return


""" Test 6 """
def test_get_max_from_csv():
    print("Testing get_max_from_csv...", end='')

    csv_data = """Name,Age,Score
Alice,20,85
Bob,22,90
Charlie,19,88"""

    assert(get_max_from_csv(csv_data, "Age") == 22)
    assert(get_max_from_csv(csv_data, "Score") == 90)
    assert(get_max_from_csv(csv_data, "Height") == None)

    print("... done!")


if __name__ == '__main__':
    test_get_max_from_csv()