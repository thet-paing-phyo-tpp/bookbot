from stats import get_num_words, get_characters_counts, sort_list
import sys

def get_book_text(file_path):
    file_content = ""

    with open(file_path) as f:
        file_content = f.read()
    
    return file_content

def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    text = get_book_text(sys.argv[1])
    count = get_num_words(text)

    
    characters_dicts = get_characters_counts(text)

    sorted_list = sort_list(characters_dicts)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")

    for item in sorted_list:
        if item["char"].isalpha() is False:
            continue

        print(f"{item["char"]}: {item["num"]}")
    
    print("============= END ===============")

main()