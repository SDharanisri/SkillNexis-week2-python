numbers = [45, 12, 89, 23, 5, 67]
# Sort in ascending order
numbers.sort(key=lambda x: x)
print("Ascending Order:", numbers)
# Sort in descending order
numbers.sort(key=lambda x: x, reverse=True)
print("Descending Order:", numbers)