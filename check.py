import json

with open('correction_rules.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

filled = [d for d in data if d.get('transformation','').strip() and d.get('transformation','').strip() != 'pop']
print('Total:', len(data))
print('With non-empty transformation:', len(filled))
print('Sample:')
for d in filled[:5]:
    print('text=', repr(d['text']), '-> transformation=', repr(d['transformation']))
