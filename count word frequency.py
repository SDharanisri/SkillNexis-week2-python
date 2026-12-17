text="python is easy pytho is powerful"
words = text.split()
frequency={}
for word in words:
    frequency[word] = frequency.get(word,0)+1
print("Words Frequency:",frequency)

