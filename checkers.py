import re

VOWEL_SOUND_EXCEPTIONS = [
    r"^uni", r"^use", r"^u[bcdfgkpstv]", r"^one", r"^ou"
]

SILENT_H_WORDS = [
    r"^hour", r"^honest", r"^honor", r"^heir"
]

def starts_with_vowel_sound(word):
    w = word.lower()
    w = re.sub(r"[^\w]", "", w)

    for pat in SILENT_H_WORDS:
        if re.match(pat, w):
            return True

    for pat in VOWEL_SOUND_EXCEPTIONS:
        if re.match(pat, w):
            return False

    return w.startswith(("a", "e", "i", "o", "u"))

def check_articles(text):
    issues = []
    tokens = text.split()

    for i in range(len(tokens) - 1):
        word = tokens[i].lower()
        next_word = tokens[i + 1]
        clean_next = re.sub(r"[^\w]", "", next_word)

        if word in ("a", "an") and clean_next:
            vowel_sound = starts_with_vowel_sound(clean_next)

            if word == "a" and vowel_sound:
                issues.append(f"Use 'an' before vowel sound: '{tokens[i]} {tokens[i+1]}'")
            if word == "an" and not vowel_sound:
                issues.append(f"Use 'a' before consonant sound: '{tokens[i]} {tokens[i+1]}'")

    return issues
