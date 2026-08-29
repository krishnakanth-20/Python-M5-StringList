from q7_keyboard_shift_encrypt import keyboard_shift_encrypt 

def test_keyboard_shift_encrypt():
    assert(keyboard_shift_encrypt("abc") == "bcd")
    assert(keyboard_shift_encrypt("xyz") == "yza")
    assert(keyboard_shift_encrypt("XYZ") == "YZA")
    assert(keyboard_shift_encrypt("a") == "b")
    assert(keyboard_shift_encrypt("z") == "a")
    assert(keyboard_shift_encrypt("AbC") == "BcD")
    assert(keyboard_shift_encrypt("CS-101!") == "DT-101!")
    assert(keyboard_shift_encrypt("Hello World")
           == "Ifmmp Xpsme")
    assert(keyboard_shift_encrypt("") == "")