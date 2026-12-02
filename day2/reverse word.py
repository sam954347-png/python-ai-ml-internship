
sentence = input("Enter a sentence: ")

words = sentence.split()
reversed_words = words[::-1]

print("Reversed:", " ".join(reversed_words))
