""" Question 7: keyboard_shift_encrypt """

import string

"""
Input: string s
Output: encrypted string where each letter is replaced
        by the next letter in the alphabet
"""
def keyboard_shift_encrypt(s):
    return


""" Test 7 """
def test_keyboard_shift_encrypt():
    print("Testing keyboard_shift_encrypt...", end='')

    assert(keyboard_shift_encrypt("abc") == "bcd")
    assert(keyboard_shift_encrypt("xyz") == "yza")
    assert(keyboard_shift_encrypt("Hello!") == "Ifmmp!")
    assert(keyboard_shift_encrypt("Python 3") == "Qzuipo 3")
    assert(keyboard_shift_encrypt("") == "")

    print("... done!")


if __name__ == '__main__':
    test_keyboard_shift_encrypt()