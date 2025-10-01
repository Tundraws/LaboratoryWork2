def word_frequency(file_path: str):
    with open(file_path,encoding="utf-8") as file:
        text = file.read()

    for char in ",.!?;:-\n":
        text = text.replace(char, " ")
    text = text.lower()

    words = text.split()
    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency

print(f"Частота слов в файле: {word_frequency('example.txt')}")