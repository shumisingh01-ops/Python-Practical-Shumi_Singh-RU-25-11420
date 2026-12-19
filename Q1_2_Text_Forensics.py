# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 1 | Question: 1.2
# Text forensics and password policy auditor

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = text.split()
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = sum(ch.isupper() for ch in text)
lower = sum(ch.islower() for ch in text)
digits = sum(ch.isdigit() for ch in text)
spaces = text.count(" ")
special = sum(not ch.isalnum() and not ch.isspace() for ch in text)

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase characters:", upper)
print("Lowercase characters:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words if len(w) > 1 and w.lower().strip(".,!?") == w.lower().strip(".,!?")[::-1]]
print("Palindrome words:", palindrome_words)
print("Reversed words:", [w[::-1] for w in words])

# Mask the middle part of an email-like word, if present
masked_words = []
for word in words:
    if "@" in word:
        name, sep, domain = word.partition("@")
        masked_words.append(name[:1] + "***@" + domain)
    else:
        masked_words.append(word)
print("Masked preview:", " ".join(masked_words))

rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    " " not in password
]
print("\n--- PASSWORD REPORT ---")
rule_names = ["At least 10 characters", "Uppercase and lowercase", "Contains a digit",
              "Contains a symbol", "No spaces"]
for name, passed in zip(rule_names, rules):
    print(name + ":", "Pass" if passed else "Fail")

score = sum(rules)
print("Password strength:", score, "/ 5")
