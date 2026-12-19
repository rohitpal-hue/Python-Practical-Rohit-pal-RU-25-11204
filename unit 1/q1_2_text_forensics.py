# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 1
# Question: 1.2

"""Text Forensics & Password Policy Auditor"""
import string


def mask_token(tok):
    core = tok.strip(string.punctuation.replace("@", "").replace("+", ""))
    if "@" in core and "." in core.split("@")[-1]:          # email
        user, domain = core.split("@", 1)
        return core[0] + "*" * (len(user) - 1) + "@" + domain
    digits = [c for c in core if c.isdigit()]
    if len(digits) >= 10 and len(digits) == len(core.replace("+", "").replace("-", "")):  # phone
        return core[:-4].replace(core[:-4], "*" * len(core[:-4])) + core[-4:]
    return tok


def analyse(text):
    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    print(f"Words: {len(words)} | Sentences: {len(sentences)}")
    print("Uppercase:", sum(c.isupper() for c in text),
          "| Lowercase:", sum(c.islower() for c in text),
          "| Digits:", sum(c.isdigit() for c in text))
    print("Special symbols:", sum(c in string.punctuation for c in text),
          "| Spaces:", text.count(" "))
    pal = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    print("Palindrome words:", pal or "None")
    print("Reversed words:", " ".join(w[::-1] for w in words))
    print("Masked preview:", " ".join(mask_token(t) for t in text.split()))


def password_score(pw):
    rules = {
        "Length >= 10": len(pw) >= 10,
        "Mixed case": any(c.isupper() for c in pw) and any(c.islower() for c in pw),
        "Contains digit": any(c.isdigit() for c in pw),
        "Contains symbol": any(c in string.punctuation for c in pw),
        "No spaces": " " not in pw,
    }
    for name, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    score = sum(rules.values())
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    paragraph = input("Enter a paragraph: ")
    password = input("Enter a candidate password: ")
    print("\n--- TEXT REPORT ---")
    analyse(paragraph)
    print("\n--- PASSWORD AUDIT ---")
    password_score(password)
