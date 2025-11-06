import sys
from stats import count_words, count_characters, character_sort

def get_book_text(filepath):
	with open(filepath) as f:
		return f.read()

def main(path):
	book = get_book_text(path)
	num_words = count_words(book)
	print(f"Found {num_words} total words")

	char_counts = count_characters(book)
	sorted_chars = character_sort(char_counts)
	print(f"--------- Character Count ---------")
	for item in sorted_chars:
		char = item["char"]
		count = item["num"]
		if char.isalpha():
			print(f"{char}: {count}")

if __name__ == "__main__":
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	main(sys.argv[1])

