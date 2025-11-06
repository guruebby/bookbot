def count_words(s) -> int:
	return len(s.split())

def count_characters(text):
	characters = {}
	for char in text:
		char = char.lower()
		if char in characters:
			characters[char] = characters[char] + 1
		else:
			characters[char] = 1
	return characters

def sort_on(characters):
	return characters["num"]

def character_sort(characters):
	my_list = []
	for k, v in characters.items():
		my_list.append({"char": k, "num": v})

	my_list.sort(reverse=True,key=sort_on)
	return my_list




