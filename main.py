from stats import word_count , count_char, get_sorted 
import sys
def get_book_text(file_path):
   with open(file_path) as f:
    file_content = f.read()
    return file_content


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    # ✅ MUST be outside the if block
    book_path = sys.argv[1]

    text = get_book_text(book_path)
    count = word_count(text)
    char_counts = count_char(text)
    sorted_chars = get_sorted(char_counts)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")

    for item in sorted_chars:
        char = item["char"]
        count = item["num"]
        if char.isalpha():
            print(f"{char}: {count}")

    print("============= END ===============")

main()