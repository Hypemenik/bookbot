def count_word(book):
    words = book.split()
    return len(words)

def count_letters(book):
    letters: dict[str,int] = {}
    for item in book:
            char = item.lower()
            if char.isalpha():  # Only count alphabetic characters
                if char in letters:
                    letters[char] += 1
                else:
                    letters[char] = 1
    return letters

def sort_on(items):
    return items["num"]


def sort_dict(letters: dict[str, int]) -> list[dict[str, int]]:
    # Convert dictionary to list of dictionaries
    char_list = []
    for char, count in letters.items():
        char_dict = {"char": char, "num": count}
        char_list.append(char_dict)
    
    # Sort the list from greatest to least by count
    char_list.sort(reverse=True, key=sort_on)
    
    return char_list