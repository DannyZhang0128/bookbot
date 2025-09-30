def word_count(text):
    words = text.split()
    return len(words)
def char_count(text):
    characters = {}
    for char in text:
        if char.isalpha():
            char = char.lower()
        characters[char] = characters.get(char, 0) + 1
    return characters

def sort_char(char_dict):
    sorted = []
    for char in char_dict:
        if char.isalpha():
            sorted.append((char, char_dict[char]))
    sorted.sort(key = sort_num, reverse = True)
    return sorted

def sort_num(num_dict):
    return num_dict[1]