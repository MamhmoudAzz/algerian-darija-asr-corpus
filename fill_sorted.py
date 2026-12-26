import json
import re

# Comprehensive French -> Arabic Darija transliteration
# Based on manual corrections in correction_rules.json

# Manual override dictionary (manual overrides)
MANUAL = {
    # Numbers / symbols
    '+': 'بليس',
    '-': 'موان',
    '%': 'بورسون',

    # Common French words
    'je': 'جو', 'Je': 'جو',
    'tu': 'تي', 'vous': 'فوس', 'il': 'ايل', 'elle': 'ال',
    'nous': 'نوس', 'ils': 'ايل', 'elles': 'ال',
    'le': 'لي', 'la': 'لا', 'les': 'ليس', 'l\'': 'ل',
    'de': 'دي', 'du': 'دي', 'des': 'ديس', 'd\'': 'د',
    'un': 'ين', 'une': 'يني',
    'et': 'يت', 'ou': 'و', 'mais': 'مايس',
    'que': 'كي', 'qui': 'كي', 'qu\'': 'ك',
    'en': 'ين', 'dans': 'دانس', 'sur': 'سير', 'avec': 'افيك',
    'pour': 'بور', 'par': 'بار', 'sans': 'سان', 'au': 'و',
    'aux': 'وكس', 'ce': 'كي', 'cet': 'كيت', 'cette': 'كيتي',
    'ces': 'كيس', 'mon': 'مون', 'ton': 'تون', 'son': 'سون',
    'ma': 'ما', 'ta': 'تا', 'sa': 'سا', 'notre': 'نوتري',
    'votre': 'فوتري', 'leur': 'لور', 'nos': 'نو', 'vos': 'فو',
    'leurs': 'لورس', 'est': 'يست', 'sont': 'سون', 'ont': 'ون',
    'a': 'ا', 'y': 'ي', 'ne': 'ني', 'pas': 'باس',
    'tout': 'توت', 'tous': 'توس', 'toute': 'توتي', 'toutes': 'توتيس',
    'bien': 'بيان', 'très': 'تري', 'plus': 'بليس', 'moins': 'موان',
    'aussi': 'وسي', 'même': 'ميم', 'encore': 'ينكور',
    'c\'est': 'سي', 'c\'était': 'ك يتيت',
    'il y a': 'ي ي ا',
    'je suis': 'جو سوي',
    'qu\'il': 'كيل', 'qu\'elle': 'كيل', 'qu\'on': 'كون',
    'donc': 'دونك', 'alors': 'الور', 'car': 'كار',
    'cela': 'سيلا', 'ça': 'سا', 'ceci': 'سيسي',
    'euh': 'و', 'ah': 'ا', 'oh': 'و', 'oui': 'وي', 'non': 'نون',
    'merci': 'ميرسي', 'bonjour': 'بونجور',
    'après': 'ابري', 'avant': 'افان', 'depuis': 'دبوي',
    'dans': 'دان', 'entre': 'انتر',
    'faire': 'فير', 'être': 'يتر', 'avoir': 'افوار',
    'dire': 'دير', 'voir': 'فوار', 'venir': 'فنير',
    'aller': 'الي', 'prendre': 'برانdr',
    'France': 'فرانس', 'france': 'فرانس',
    'Algérie': 'الجيري', 'algérie': 'الجيري',
    'Maroc': 'ماروك', 'Paris': 'باري', 'Alger': 'الجي',
    'l\'Algérie': 'الجيري',
    'd\'Algérie': 'الجيري',
    'français': 'فرانسي', 'Français': 'فرانسي',
    'algérien': 'الجيري', 'algériens': 'الجيريان',
    'président': 'بريزيدان',
    'ministre': 'مينيستر',
    'gouvernement': 'غوفيرنمان',
    'situation': 'سيتياسيون',
    'relation': 'ريلاسيون',
    'décision': 'ديسيزيون',
    'question': 'كيستيون',
    'dialogue': 'ديالوغ',
    'coopération': 'كوبيراسيون',
    'fait': 'فيت', 'faits': 'فيت',
    'faut': 'فو',
    'parce': 'بارس',
    'pays': 'بيي',
    'deux': 'دو',
    'notre': 'نوتر',
    'bien': 'بيان',
    'autorités': 'اوتوريتي',
    'droit': 'drو',
    'accord': 'اكور',
    'the': 'ذي',
    'that': 'ذات',
    'and': 'اند',
    'to': 'تو',
    'of': 'اوف',
    'is': 'إز',
    'in': 'إن',
    'it': 'إت',
    'was': 'واز',
    'not': 'نوت',
    'b': 'ب', 'B': 'ب',
    'ab': 'اب',
    'The': 'ذي',
    'I': 'اي',
    'we': 'وي',
    'they': 'ذي',
    'are': 'ار',
    'from': 'فروم',
    'he': 'هي',
    'she': 'شي',
    'my': 'ماي',
    'your': 'يور',
    'their': 'ذير',
    'Le': 'لي', 'La': 'لا', 'Les': 'ليس',
    'De': 'دي', 'Du': 'دي', 'Des': 'ديس',
    'Un': 'ين', 'Une': 'يني',
    'Et': 'يت', 'Ou': 'و',
    'En': 'ين', 'Dans': 'دانس', 'Sur': 'سير', 'Avec': 'افيك',
    'Pour': 'بور', 'Par': 'بار', 'Sans': 'سان', 'Au': 'و',
    'Ce': 'كي', 'Cet': 'كيت', 'Cette': 'كيتي',
    'Mais': 'مايس', 'Donc': 'دونك', 'Alors': 'الور', 'Car': 'كار',
    'Nous': 'نوس', 'Vous': 'فوس', 'Ils': 'ايل', 'Elles': 'ال',
    'Il': 'ايل', 'Elle': 'ال',
    'Son': 'سون', 'Sa': 'سا', 'Ses': 'سي',
    'Tout': 'توت', 'Tous': 'توس',
    'Aussi': 'وسي', 'Même': 'ميم', 'Encore': 'ينكور',
    'Euh': 'و', 'Ah': 'ا', 'Oh': 'و', 'Oui': 'وي',
    'Merci': 'ميرسي',
    'Après': 'ابري', 'Avant': 'افان',
    'Entre': 'انتر',
    'France': 'فرانس',
    'Algérie': 'الجيري',
    'Français': 'فرانسي',
    'Président': 'بريزيدان',
    'Ministre': 'مينيستر',
    'Mon': 'مون', 'Ton': 'تون', 'Notre': 'نوتري',
    'Bien': 'بيان', 'Très': 'تري', 'Plus': 'بليس', 'Moins': 'موان',
    'Fait': 'فيت', 'Faut': 'فو',
    'Pays': 'بيي',
    'Deux': 'دو',
}

def phonetic_transliterate(word):
    """
    Phonetic French/Latin -> Arabic Darija transliteration.
    Applied only when no manual mapping exists.
    """
    w = word.lower()
    
    # Multi-char replacements (order matters - longest first)
    patterns = [
        # French digraphs / special combos
        ('eau', 'و'),
        ('tion', 'سيون'),
        ('sion', 'سيون'),
        ('ille', 'ي'),
        ('ill', 'ي'),
        ('gn', 'ني'),
        ('ch', 'ش'),
        ('ph', 'ف'),
        ('qu', 'ك'),
        ('oi', 'وا'),
        ('ou', 'و'),
        ('au', 'و'),
        ('eu', 'و'),
        ('ui', 'وي'),
        ('ai', 'ي'),
        ('ei', 'ي'),
        ('in', 'ان'),
        ('un', 'ان'),
        ('on', 'ون'),
        ('an', 'ان'),
        ('en', 'ان'),
        ('é', 'ي'),
        ('è', 'ي'),
        ('ê', 'ي'),
        ('ë', 'ي'),
        ('à', 'ا'),
        ('â', 'ا'),
        ('î', 'ي'),
        ('ô', 'و'),
        ('û', 'و'),
        ('ù', 'و'),
        ('ç', 'س'),
        ('ñ', 'ن'),
        # Consonants
        ('b', 'ب'),
        ('c', 'ك'),
        ('d', 'د'),
        ('f', 'ف'),
        ('g', 'غ'),
        ('h', ''),
        ('j', 'ج'),
        ('k', 'ك'),
        ('l', 'ل'),
        ('m', 'م'),
        ('n', 'ن'),
        ('p', 'ب'),
        ('r', 'ر'),
        ('s', 'س'),
        ('t', 'ت'),
        ('v', 'ف'),
        ('w', 'و'),
        ('x', 'كس'),
        ('y', 'ي'),
        ('z', 'ز'),
        ('q', 'ك'),
        # Vowels (after consonants handled above)
        ('a', 'ا'),
        ('e', 'ي'),
        ('i', 'ي'),
        ('o', 'و'),
        ('u', 'و'),
    ]
    
    result = w
    for fr, ar in patterns:
        result = result.replace(fr, ar)
    
    return result

def transform_word(word):
    """
    Transform a single word/token.
    - If all Arabic/numbers, leave as-is
    - If in manual dict, use that
    - Otherwise phonetically transliterate
    """
    stripped = word.strip(".,;:!?\"'()[]{}…-")
    
    # Skip if empty
    if not stripped:
        return word
    
    # Check manual dict first (exact match)
    if word in MANUAL:
        return MANUAL[word]
    if stripped in MANUAL:
        return MANUAL[stripped]
    
    # Check if it's purely Arabic or number (no Latin letters)
    if not re.search(r'[a-zA-ZÀ-öø-ÿ]', stripped):
        return word  # pure Arabic or digits, keep as-is
    
    # Apply phonetic transliteration
    return phonetic_transliterate(stripped)

def transform_text(text):
    """Transform all words in a text string."""
    # Split by spaces, transform each token
    tokens = text.split(' ')
    result_tokens = []
    for token in tokens:
        result_tokens.append(transform_word(token))
    return ' '.join(result_tokens)

# Load correction_rules_sorted.json
with open('correction_rules_sorted.json', 'r', encoding='utf-8') as f:
    sorted_data = json.load(f)

print(f'Loaded {len(sorted_data)} entries from correction_rules_sorted.json')

matched_manual = 0
matched_phonetic = 0

for item in sorted_data:
    word = item.get('text', '').strip()
    
    # Check if it has Latin letters
    has_latin = bool(re.search(r'[a-zA-ZÀ-öø-ÿ]', word))
    
    if not has_latin:
        # Pure Arabic or number, keep text as transformation
        item['transformation'] = word
        continue
    
    # Try manual lookup
    if word in MANUAL:
        item['transformation'] = MANUAL[word]
        matched_manual += 1
    elif word.lower() in MANUAL:
        item['transformation'] = MANUAL[word.lower()]
        matched_manual += 1
    else:
        # Apply phonetic transliteration
        item['transformation'] = transform_text(word)
        matched_phonetic += 1

print(f'Manual matches: {matched_manual}')
print(f'Phonetic transliterations: {matched_phonetic}')

# Show sample results
print('\nSample transformations:')
for item in sorted_data[:50]:
    if re.search(r'[a-zA-ZÀ-öø-ÿ]', item.get('text', '')):
        print(f"  '{item['text']}' -> '{item['transformation']}'")

# Save back
with open('correction_rules_sorted.json', 'w', encoding='utf-8') as f:
    json.dump(sorted_data, f, ensure_ascii=False, indent=4)

print('\nSaved to correction_rules_sorted.json')
