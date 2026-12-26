import os
import json
import re
import time

CORRECTION_RULES_PATH = r'./correction_rules.json'
OUTPUT_DIR = r'./output2'

def main():
    print("Loading correction_rules.json...")
    with open(CORRECTION_RULES_PATH, 'r', encoding='utf-8') as f:
        correction_rules = json.load(f)
    
    pop_rules = set()
    replace_rules = {}
    
    # Sort mappings by length descending so longer phrases match first
    correction_rules.sort(key=lambda x: len(x.get('text', '')), reverse=True)

    for item in correction_rules:
        text = item.get('text', '')
        transformation = item.get('transformation', '')
        if not text:
            continue
            
        if transformation == 'pop':
            pop_rules.add(text)
        else:
            if text not in replace_rules:
                replace_rules[text] = transformation

    print(f"Loaded {len(pop_rules)} pop rules and {len(replace_rules)} replacement rules.")

    total_files_changed = 0
    total_popped = 0
    total_replaced = 0
    
    # Regex to remove punctuation: , ; : ! . - + ?
    punct_pattern = re.compile(r'[,;:\!\.\-\+\?]')

    # Pre-compile regex for faster execution
    # Escape words and join them for replace regex
    sorted_rep_words = sorted(replace_rules.keys(), key=len, reverse=True)
    if sorted_rep_words:
        rep_pattern_str = r'(?<!\S)(' + '|'.join(map(re.escape, sorted_rep_words)) + r')(?!\S)'
        rep_pattern = re.compile(rep_pattern_str)
    else:
        rep_pattern = None

    sorted_pop_words = sorted(pop_rules, key=len, reverse=True)
    if sorted_pop_words:
        pop_pattern_str = r'(?<!\S)(' + '|'.join(map(re.escape, sorted_pop_words)) + r')(?!\S)'
        pop_pattern = re.compile(pop_pattern_str)
    else:
        pop_pattern = None

    print("Processing transcript files...")
    
    for filename in os.listdir(OUTPUT_DIR):
        if not filename.endswith('.json'):
            continue
            
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            try:
                transcript_data = json.load(f)
            except json.JSONDecodeError:
                continue
                
        new_data = []
        file_changed = False
        
        for block in transcript_data:
            if not isinstance(block, dict) or 'transcript'not in block:
                new_data.append(block)
                continue
                
            orig_text = block['transcript']
            
            # Check pop rules
            should_pop = False
            if pop_pattern and pop_pattern.search(orig_text):
                should_pop = True
            
            if should_pop:
                total_popped += 1
                file_changed = True
                continue # Delete the object by not adding it to new_data
                
            # Apply replace rules
            new_text = orig_text
            
            if rep_pattern:
                # We need a function to map matched text to replacement
                def repl_func(match):
                    nonlocal total_replaced
                    total_replaced += 1
                    return replace_rules[match.group(1)]
                
                new_text, subs_made = rep_pattern.subn(repl_func, new_text)
                if subs_made > 0:
                    file_changed = True
                    
            # Apply punctuation removal
            new_text = punct_pattern.sub('', new_text)
            
            # Apply space cleanup
            new_text = re.sub(r'\s+', ' ', new_text).strip()
            
            if new_text != orig_text:
                block['transcript'] = new_text
                file_changed = True
                
            new_data.append(block)
            
        if file_changed:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(new_data, f, ensure_ascii=False, indent=4)
            total_files_changed += 1

    print(f"Finished. Changed {total_files_changed} files.")
    print(f"Total objects popped (deleted): {total_popped}")
    print(f"Total replacements made: {total_replaced}")

if __name__ == '__main__':
    main()
