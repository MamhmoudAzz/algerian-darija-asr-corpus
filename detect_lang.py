import os
import json
import re

directory = r'./output2'

french_words = {'le', 'la', 'les', 'un', 'une', 'de', 'et', 'est', 'dans', 'pour', 'qui', 'que', 'pas', 'sur', 'ce', 'il'}
english_words = {'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i', 'it', 'for', 'not', 'on', 'with', 'he'}

results = {'french': [], 'english': [], 'unknown': []}

for filename in os.listdir(directory):
    if not filename.endswith('.json'):
        continue
    filepath = os.path.join(directory, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read().lower()
        
    words = set(re.findall(r'\b[a-z]+\b', content))
    
    fr_count = len(words.intersection(french_words))
    en_count = len(words.intersection(english_words))
    
    if fr_count > en_count and fr_count > 2:
        results['french'].append(filename)
    elif en_count > fr_count and en_count > 2:
        results['english'].append(filename)
    else:
        results['unknown'].append(filename)

print(f'French files: {len(results["french"])}')
print(f'English files: {len(results["english"])}')
print(f'Unknown files: {len(results["unknown"])}')
print('\nFrench files sample:', results['french'][:10])
print('English files sample:', results['english'][:10])
print('Unknown files:', results['unknown'])

with open(r'./lang_results.json', 'w') as out:
    json.dump(results, out, indent=2)
