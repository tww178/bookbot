from stats import get_num_words, get_chara_count, get_sorted_list
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_file = sys.argv[1]
    returned_text_string = get_book_text(path_to_file)
    num_words = get_num_words(returned_text_string)
    chara_count_dict = get_chara_count(returned_text_string)
    sorted_character_list = get_sorted_list(chara_count_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for dict in sorted_character_list:
        if dict["char"].isalpha() == True:
            print(f"{dict["char"]}: {dict["num"]}") #then what if I want to print the key of the dictionary????How to access the dictionary's key?
        else:
            continue
    

    

main()
