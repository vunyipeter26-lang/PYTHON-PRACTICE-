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