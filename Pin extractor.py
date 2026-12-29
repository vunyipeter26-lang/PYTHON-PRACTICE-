def pin_extractor(poems):
    for poem in poems:
    secret_code = ''
        lines = poem.spilt('\n')
        for line_index, line in enumerate(lines):
            words = line.spilt()
            if len(words) > line_index:
               secret_code += str(len(words[line_index]))
            else:
                secret_code += '0'
    return secret_code

poem = """Stars and the moon shine and the sky white and until the end of the night"""
poem2 = 'The grass is green\nhere and there\nhoping for rain\nbefore it turns yellow'
poem3 = 'There\nonce\nwas\na\ndragon'