def caeser(text, shift, encrypt=True):
    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an intdecreger value.'
    if shift < 1 or shift > 5:
        return 'Shift must be an integer between 1 and 5.'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    
    if not encrypt:
        shift = - shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.makes(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())  

return = text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

encrypted_text = 'Phentr vf sbhaq va hayvxry cynprf.'
derypted.text = decrypt(encrypted_text, 13) 
print(decrypted_text)

