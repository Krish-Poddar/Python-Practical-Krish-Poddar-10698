# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 1 | Question: 1.2
import string

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.split(".") if s.strip()]
counts = {"uppercase": 0, "lowercase": 0, "digits": 0, "special_symbols": 0, "spaces": 0}

for char in paragraph:
    if char.isupper():
        counts["uppercase"] += 1
    elif char.islower():
        counts["lowercase"] += 1
    elif char.isdigit():
        counts["digits"] += 1
    elif char.isspace():
        counts["spaces"] += 1
    else:
        counts["special_symbols"] += 1

clean_words = [word.strip(string.punctuation) for word in words]
palindromes = [word for word in clean_words if len(word) > 1 and word.lower() == word.lower()[::-1]]
reversed_words = [word[::-1] for word in words]

def mask_text(text):
    if len(text) <= 4:
        return "*" * len(text)
    return text[:2] + "*" * (len(text) - 4) + text[-2:]

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password),
]

print("\n--- Text Forensics Report ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Character breakdown:", counts)
print("Palindrome words:", palindromes)
print("Reversed words:", reversed_words)
print("Masked preview:", mask_text(paragraph))
print("\n--- Password Audit ---")
labels = ["Length >= 10", "Mixed case", "Contains digit", "Contains symbol", "No spaces"]
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
print("Strength score:", sum(rules), "/ 5")
