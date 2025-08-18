from stats import get_num_words, get_num_char, sort_list

def main():
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    else:
        path_to_file = sys.argv[1]
    
    book_text = get_book_text(path_to_file)
    num_words = get_num_words(book_text)
    num_char = get_num_char(book_text)
    sorted_char = sort_list(num_char)

    print("============ BOOKBOT ============\n"
          f"Analyzing book found at {path_to_file}...\n"
          "----------- Word Count ----------\n"
          f"Found {num_words} total words\n"
          "--------- Character Count -------")
    for dict in sorted_char:
        if dict["char"].isalpha():
            print(f'{dict["char"]}: {dict["num"]}')
    print("============= END ===============")
def get_book_text(path):
    with open(path) as f:
        return f.read()
    

main()