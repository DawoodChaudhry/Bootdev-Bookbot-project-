from stats import count_words
from stats import ct
from stats import sorteddict
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:  
        book_path = sys.argv[1]
    book_content = get_book_content(book_path)
    total_words = count_words(book_content)
    total_characters = ct(book_content)
    sorted_dictionary = sorteddict(total_characters)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {total_words} total words")
    print("-------- Character Count --------")
    #print(total_characters)
    for item in sorted_dictionary:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
    

def get_book_content(path): #Get content of the book and read it
    with open(path) as f:
        return f.read()



main()