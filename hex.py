def is_valid_hex_code(code):
    if code[0] != "#" or len(code) != 7:
        return False
    
    color_chars = list('abcdef0123456789')
    for char in code[1:].lower():
        if char not in color_chars:
            return False
        return True


print(is_valid_hex_code("#CD5C5C")) #> True
print(is_valid_hex_code("#EAECEE")) #> True
print(is_valid_hex_code("#eaecee")) #> True

print(is_valid_hex_code("#CD5C58C"))
# Prints False
# Length exceeds 6

print(is_valid_hex_code("#CD5C5Z"))
# Prints False
# Not all alphabetic characters in A-F