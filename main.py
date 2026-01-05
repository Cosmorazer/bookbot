from stats import get_num_words, get_occurence_characters, prettier
import sys

def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()

def main():
    #book_path = "books/frankenstein.txt"
    #print(get_book_text())
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        print("============ BOOKBOT ============")
        print("Analyzing book found at books/frankenstein.txt...")
        book_text = get_book_text(book_path)
        print("----------- Word Count ----------")
        print(f"Found {get_num_words(book_text)} total words")
        occurence_dict = get_occurence_characters(book_text)
        print("--------- Character Count -------")
        #print(occurence_dict)
        #print("--------------Now Printing Prettier---------------")
        prettier_occurence_list = prettier(occurence_dict)
        for d in prettier_occurence_list:
            print(f"{d["char"]}: {d["num"]}")
        print("============= END ===============")
        sys.exit(0)

main()