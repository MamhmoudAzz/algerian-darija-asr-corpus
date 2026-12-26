import json
import re

# Load correction_rules_sorted.json
with open('correction_rules_sorted.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Collect all words that contain Latin letters (French words)
french_words = []
seen = set()

for item in data:
    word = item.get('text', '').strip()
    # Only include words with Latin characters
    if re.search(r'[a-zA-ZÀ-öø-ÿ]', word) and word not in seen:
        seen.add(word)
        french_words.append(word)

print(f"Found {len(french_words)} unique French words")

# Write to dictionary txt file
with open('french_darija_dict.txt', 'w', encoding='utf-8') as f:
    f.write("man = {\n")
    for word in french_words:
        # Escape single quotes inside the word
        escaped = word.replace("'", "\\'")
        f.write(f"    '{escaped}': '',\n")
    f.write("}\n")

print("Saved to french_darija_dict.txt")
