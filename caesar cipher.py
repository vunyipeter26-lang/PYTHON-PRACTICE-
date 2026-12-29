def caeser():
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shift = 5
    shifted_alphabet = alphabet[shift:]
    print(shifted_alphabet)

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.makes trans(alphabet, shifted_alphabet)
    text = 'hello world'