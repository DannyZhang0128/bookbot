from stats import word_count, char_count, sort_char
import sys


def get_book_text(book_path):
    with open(book_path) as f:
        return f.read()

def report(book_path):
    text = get_book_text(book_path) 
    sorted_chars = sort_char(char_count(text))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")

    print("----------- Word Count ----------")
    print(f"Found {word_count(text)} total words")
    print("-------- Character Count -------")
    for char, count in sorted_chars:
        print(f"{char}: {count}")
    print("============= END ===============")
def main():
    print(sys.argv)
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1] 
    report(book_path)
   
main()