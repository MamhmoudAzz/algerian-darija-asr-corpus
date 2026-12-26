import json
import re

def transliterate_french_to_darija(word):
    # This is a heuristic phonetic transliteration from French to Arabic Script for Darija
    word = word.lower()
    
    # Complex multigraphs
    word = word.replace('eau', 'و')
    word = word.replace('ou', 'و')
    word = word.replace('au', 'و')
    word = word.replace('ch', 'ش')
    word = word.replace('ph', 'ف')
    word = word.replace('qu', 'ك')
    word = word.replace('gn', 'ني')
    word = word.replace('tion', 'سيون')
    word = word.replace('ssion', 'سيون')
    word = word.replace('oi', 'وا')
    word = word.replace('ui', 'وي')
    word = word.replace('ille', 'ي')
    word = word.replace('ill', 'ي')
    word = word.replace('eu', 'و')
    
    # Consonants and simple mapping
    mapping = {
        'b': 'ب',
        'c': 'ك', # Simplified, context sensitive but hard to do perfectly without rules
        'd': 'د',
        'f': 'ف',
        'g': 'ڨ', # Or ق
        'h': '',
        'j': 'ج',
        'k': 'ك',
        'l': 'ل',
        'm': 'م',
        'n': 'ن',
        'p': 'ب',
        'q': 'ك',
        'r': 'ر',
        's': 'س',
        't': 'ت',
        'v': 'ف',
        'w': 'و',
        'x': 'كس',
        'z': 'ز',
        'a': 'ا',
        'e': 'ي', # simplified
        'i': 'ي',
        'o': 'و',
        'u': 'ي',
        'y': 'ي',
        'é': 'ي',
        'è': 'ي',
        'ê': 'ي',
        'à': 'ا',
        'ç': 'س'
    }
    
    # Specific common Darija words
    common_words = {
        "je": "جو",
        "tu": "تي",
        "il": "ايل",
        "elle": "ال",
        "nous": "نوس",
        "vous": "فوس",
        "ils": "ايل",
        "elles": "ال",
        "oui": "وي",
        "non": "نون",
        "merci": "ميرسي",
        "bonjour": "بونجور",
        "salut": "سالي",
        "ca": "سا",
        "va": "فا",
        "bien": "بيان",
        "très": "تري",
        "plus": "بليس",
        "moins": "موان",
        "pourcent": "بورسون",
        "avec": "افيك",
        "sans": "سان",
        "pour": "بور",
        "alger": "الجي",
        "algérie": "لجيري",
        "aujourd'hui": "أوجوردوي",
        "c'est": "سي",
    }
    
    # Try fully matching common words
    if word in common_words:
        return common_words[word]

    res = ""
    for char in word:
        if char in mapping:
            res += mapping[char]
        else:
            res += char
            
    # Clean up multiple same characters in Arabic
    res = re.sub(r'(.)\1+', r'\1', res)
    # Remove 'ي'at the end if it was from 'e' (heuristically, French words ending in e usually are silent)
    # This is a bit risky but makes words like 'table' -> 'طابل'instead of 'تابلي', though we mapped e->ي
    # Let's just return the naive transliteration
    return res

def is_mostly_latin(text):
    # Check if text contains latin letters
    return bool(re.search(r'[a-zA-Z]', text))

def transform_text(t):
    # 1. Remove quotes
    t = t.replace('\"', '')
    # 2. Remove commas
    t = t.replace(',', '')
    # 3. Remove dots that are NOT between digits
    t = re.sub(r'(?<!\d)\.|\.(?!\d)', '', t)
    # 4. Replace % with بورسون
    t = t.replace('%', 'بورسون')
    # 5. Replace + with بليس
    t = t.replace('+', 'بليس')
    # 6. Replace - with موان
    t = t.replace('-', 'موان')
    t = t.strip()
    
    # Wait, the user said "write other french words arabic darija". 
    # Usually this means if it's a Latin alphabet word, replace it with its Darija phonetic equivalent.
    
    words = []
    for w in t.split():
        if is_mostly_latin(w):
            words.append(transliterate_french_to_darija(w))
        else:
            words.append(w)
            
    return ' '.join(words)

with open('correction_rules.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for item in data:
    item['transformation'] = transform_text(item['text'])

print("Sample transformations:")
for item in data[:30]:
    if is_mostly_latin(item['text']) or any(c in item['text'] for c in '%+-'):
         print(f"{item['text']} -> {item['transformation']}")

# Write back to file as requested:
with open('correction_rules.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
    print("Saved to correction_rules.json")
