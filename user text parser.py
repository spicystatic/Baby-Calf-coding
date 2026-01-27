text = input("enter text here: ") 
letters_input = input("enter three random letters: ")
letters = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")
letters_input = letters_input.lower()
print(letters_input)

print("\n) Letter Frequency in Text Parser: ")
for letter in letters_input:
    frequency = text.count(letter)
    print(f"The letter '{letter}' appears {frequency} times in the text.")
        
        
        
words = text.split()           
word_count = len(words)
print(f"\n) Total number of words in the text: {word_count}")
