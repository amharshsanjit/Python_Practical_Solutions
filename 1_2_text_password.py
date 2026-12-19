# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 1 | Q1.2
import re
text = input("Enter paragraph: ")
pwd = input("Enter candidate password: ")
words = re.findall(r"\b\w+\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print("\nWord count:", len(words), "Sentence count:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))
print("Palindrome words:", [w for w in words if len(w)>1 and w.lower()==w.lower()[::-1]])
print("Reversed words:", [w[::-1] for w in words])
print("Masked preview:", text[:3] + "*"*max(0, len(text)-6) + text[-3:] if len(text)>6 else "*"*len(text))
rules = [len(pwd)>=10, any(c.islower() for c in pwd) and any(c.isupper() for c in pwd),
         any(c.isdigit() for c in pwd), any(not c.isalnum() and not c.isspace() for c in pwd),
         not any(c.isspace() for c in pwd)]
print("Password score:", sum(rules), "/ 5")
print("Rule results:", rules)
