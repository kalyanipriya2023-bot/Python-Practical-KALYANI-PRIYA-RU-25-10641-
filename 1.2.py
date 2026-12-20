

import re


def mask_contact(text: str) -> str:
    text = re.sub(
        r"([A-Za-z0-9._%+-])([A-Za-z0-9._%+-]*)(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
        lambda m: f"{m.group(1)}***{m.group(3)}",
        text,
    )
    text = re.sub(r"\b(\d{2})\d{6}(\d{2})\b", r"\1******\2", text)
    return text


def audit_password(password: str) -> tuple[int, dict[str, bool]]:
    rules = {
        "length_ge_10": len(password) >= 10,
        "mixed_case": any(c.islower() for c in password) and any(c.isupper() for c in password),
        "has_digit": any(c.isdigit() for c in password),
        "has_symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "no_spaces": " " not in password,
    }
    score = sum(rules.values())
    return score, rules


def analyze_text(paragraph: str, password: str) -> None:
    words = [w.strip(".,!?;:\"'()[]{}") for w in paragraph.split()]
    words = [w for w in words if w]
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    symbols = sum(1 for c in paragraph if not c.isalnum() and not c.isspace())

    palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]
    masked = mask_contact(paragraph)

    score, rules = audit_password(password)

    print("=== Text Forensics Report ===")
    print(f"Words: {len(words)} | Sentences: {len(sentences)}")
    print(
        f"Chars -> Upper: {upper}, Lower: {lower}, Digits: {digits}, "
        f"Symbols: {symbols}, Spaces: {spaces}"
    )
    print(f"Palindrome words: {palindromes}")
    print(f"Reversed words: {' '.join(reversed_words)}")
    print(f"Masked preview: {masked}")
    print("\n=== Password Audit ===")
    print(f"Strength Score: {score}/5 | Rules: {rules}")


if __name__ == "__main__":
    sample_para = (
        "Madam saw civic radar at noon. Contact kalyani@example.com or 9876543210 for 2 reports!"
    )
    sample_pwd = "Secur3@Pass2026"
    analyze_text(sample_para, sample_pwd)