with open("sample.txt", "r") as file:
    text = file.read()
# Count words, lines and characters
words = text.split()
lines = text.splitlines()
characters = len(text)
print("Total Words:", len(words))
print("Total Lines:", len(lines))
print("Total Characters:", characters)
