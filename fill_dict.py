import json
import re

with open('correction_rules_sorted.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

word_to_trans = {}
for item in data:
    word = item.get('text', '').strip()
    trans = item.get('transformation', '')
    if trans and trans != word:
        word_to_trans[word] = trans
        word_to_trans[word.lower()] = trans

with open('french_darija_dict.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

out_lines = []
for line in lines:
    # Match lines like:    'word': 'translated'
    # Or lines that are already translated but missing comma
    # Just to be safe, we will re-parse from the original empty dict state 
    # Or just extract the word and rebuild the line.
    
    match = re.match(r"^\s*'(.+)':.*$", line)
    if match and line.strip() != "man = {"and line.strip() != "}":
        escaped_word = match.group(1)
        word = escaped_word.replace("\\'", "'")
        
        trans = word_to_trans.get(word, '')
        if not trans:
            trans = word_to_trans.get(word.lower(), '')
            
        escaped_trans = trans.replace("'", "\\'")
        out_lines.append(f"    '{escaped_word}': '{escaped_trans}',\n")
    else:
        out_lines.append(line)

with open('french_darija_dict.txt', 'w', encoding='utf-8') as f:
    f.writelines(out_lines)

print("Fixed commas and repopulated french_darija_dict.txt!")
