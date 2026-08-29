from q6_get_max_from_csv import get_max_from_csv 

def test_get_max_from_csv_valid_column():
    csv_data = """Name,Marks
A,75
B,92
C,88"""
    assert(get_max_from_csv(csv_data, "Marks") == 92)

    csv_data = """Name,Marks
A,100"""
    assert(get_max_from_csv(csv_data, "Marks") == 100)

    csv_data = """Name,Marks
A,75"""
    assert(get_max_from_csv(csv_data, "Age") == None)

    csv_data = """Name,Marks
A,50
B,50
C,50"""
    assert(get_max_from_csv(csv_data, "Marks") == 50)
