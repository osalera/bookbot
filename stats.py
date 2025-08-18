def get_num_words(book_text):
    list_of_words = book_text.split()
    return len(list_of_words)

def get_num_char(book_text):
    char_dictionary = {}
    for char in book_text.lower(): 
        if char in char_dictionary: 
            char_dictionary[char] += 1 
        else:
            char_dictionary[char] = 1
    return char_dictionary

def sort_on(dict): 
    return dict["num"] 

def sort_list(num_char): 
    sorted_list = [] 
    for char in num_char: 
        total_char = num_char[char] 
        temp_dict = {"char": char, "num": total_char} 
        sorted_list.append(temp_dict) 
    sorted_list.sort(reverse=True, key=sort_on) 
    return sorted_list