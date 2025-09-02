import sys 
from stats import count_word, count_letters,sort_dict


def get_book_text(path):
    with open(path, "r") as file:
        file_contents = file.read()
    return file_contents



def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    path = sys.argv[1]  # Use command line argument

    book_text = get_book_text(path)


    letter_counts = count_letters(book_text)
    letter_counts_2 = sort_dict(letter_counts)
    
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------") 
    print(f"Found {count_word(book_text)} total words")
    print(f"--------- Character Count -------")
    for letter in letter_counts_2:
        print(f"{letter['char']}: {letter['num']}")
    print("============= END ===============")
main()