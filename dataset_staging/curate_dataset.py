#!/usr/bin/env python3
"""
Curate and sanitize captions for itslenoid/comic-illustration-dataset.
- Strips repetitive conversational prefixes.
- Repairs abrupt sentence truncations.
- Formats prompts with [TRIGGER] prefix and style descriptors for LoRA training.
- Generates Hugging Face ImageFolder compatible 'metadata.jsonl'.
- Generates updated individual .txt caption files for Kohya_ss / AI-Toolkit.
"""

import os
import glob
import json
import re

def strip_all_boilerplates(text: str) -> str:
    text = text.strip()
    
    # Common opening sentence patterns to transform directly into the subject:
    patterns_and_repls = [
        # 'The image is a black and white poster that depicts the Appliances Theater...'
        (r'^(The image|The drawing|The picture|This image)\s+(is an?|displays an?|contains an?)?\s*(black and white|monochrome)?\s*(illustration|drawing|digital drawing|digital poster|poster|art piece|comic strip|comic book illustration|diagram|photograph)?\s*(that|which)?\s*(depicts|shows|features|primarily features|includes|contains|presents)?\s+(a|an|the)\s+', r'\7 '),
        
        # 'The image depicts a man...' -> 'A man...'
        (r'^(The image|The drawing|The picture|This image)\s+(depicts|displays|shows|features|contains|presents)\s+(a|an|the)\s+', r'\3 '),
        
        # 'The image is a black and white illustration. The central focus is on a man...' -> 'A man...'
        (r'^(The image|The picture)\s+is an?\s+(black and white|comic book)?\s*(illustration|drawing|comic strip)?\.\s*(The central focus is on|The subject in the center is|The central subject is)\s+(a|an|the)?\s*', ''),
        
        # 'The image is a black and white drawing. The drawing is of a...' -> 'A...'
        (r'^(The image|The picture)\s+is an?\s+(black and white)?\s*(illustration|drawing|diagram)?\.\s*(The drawing|The illustration|The diagram)\s+is of\s+(a|an|the)?\s*', ''),
        
        # 'The image is a black and white and is a drawing or illustration. The drawing is of a...'
        (r'^(The image|The picture)\s+is an?\s+(black and white)?\s*and is a (drawing or illustration|drawing)\.\s*(The drawing|The illustration)\s+is of\s+(a|an|the)?\s*', ''),
        
        # 'The image is a black and white diagram titled...' -> 'A diagram titled...'
        (r'^(The image|The picture)\s+is an?\s+(black and white)?\s*(illustration|drawing|diagram|poster)\s+(titled|showing|comparing)\s+', r'A \3 \4 '),
        
        # 'The image is a black and white illustration that combines elements of...'
        (r'^(The image|The picture)\s+is an?\s+(black and white)?\s*(illustration|drawing)\s+that combines elements of\s+', 'Illustration combining elements of '),
        
        # Two-panel / photos strip
        (r'^(The image|This image)\s+contains two\s*(black and white\s*)?(photos|illustrations|drawings|panels)?\.\s*', r'Two \3: '),
        (r'^(The image|This image)\s+consists of two panels\.\s*', 'Two-panel comic strip: '),
        (r'^(The image|This image)\s+consists of\s+', 'Comic strip consisting of '),
        
        # General 'The image is a...'
        (r'^(The image|The picture|This image)\s+is an?\s+(black and white\s+)?(illustration|drawing|diagram|poster)?\s*(that primarily features|that includes|featuring)?\s*', ''),
        (r'^(The image|The picture|This image)\s+shows a scene from\s+', 'A scene from '),
        (r'^(The image|The picture|This image)\s+shows\s+', ''),
        (r'^(The image|The picture|This image)\s+displays\s+', ''),
        (r'^In the image,\s*', ''),
    ]
    
    for pat, repl in patterns_and_repls:
        new_text = re.sub(pat, repl, text, count=1, flags=re.IGNORECASE).strip()
        if new_text != text:
            text = new_text
            break
            
    # Clean redundant internal filler
    text = re.sub(r'\b(in the center of the image|of the image|in the image)\b', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def clean_and_format_caption(raw_text: str, trigger: str = "[TRIGGER]") -> str:
    text = strip_all_boilerplates(raw_text)
    
    # Fix trailing punctuation & truncations
    text = re.sub(r'[,;:\s\-]+$', '', text)
    
    dangling_words = {
        'a', 'an', 'the', 'is', 'are', 'was', 'were', 'has', 'have',
        'with', 'and', 'or', 'to', 'in', 'on', 'of', 'at', 'by', 'for',
        'from', 'as', 'he', 'she', 'it', 'they', 'their', 'his', 'her',
        'its', 'pair', 'textured', 'seems', 'towards', 'onto'
    }
    
    if not text.endswith(('.', '!', '?')):
        last_punct = max(text.rfind('.'), text.rfind('!'), text.rfind('?'))
        if last_punct > 30:
            trailing = text[last_punct+1:].strip()
            words = trailing.split()
            if len(words) <= 6 or (words and words[-1].lower() in dangling_words):
                text = text[:last_punct+1].strip()
            else:
                while words and words[-1].lower() in dangling_words:
                    words.pop()
                text = text[:last_punct+1].strip() + ' ' + ' '.join(words) + '.'
        else:
            words = text.split()
            while words and words[-1].lower() in dangling_words:
                words.pop()
            text = ' '.join(words) + '.'
            
    text = text.strip()
    if text:
        text = text[0].upper() + text[1:]
        
    return f"{trigger}, comic illustration, monochrome ink style. {text}"

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    raw_dir = os.path.join(base_dir, 'raw_captions')
    out_captions_dir = os.path.join(base_dir, 'captions')
    metadata_path = os.path.join(base_dir, 'metadata.jsonl')
    
    os.makedirs(out_captions_dir, exist_ok=True)
    
    raw_files = sorted(
        glob.glob(os.path.join(raw_dir, 'image*.txt')),
        key=lambda x: int(os.path.splitext(os.path.basename(x))[0].replace('image', ''))
    )
    
    print(f"Processing {len(raw_files)} caption files...")
    
    metadata_records = []
    
    for rf in raw_files:
        base_name = os.path.basename(rf)
        img_id = os.path.splitext(base_name)[0]
        img_filename = f"images/{img_id}.jpeg"
        
        with open(rf, 'r', encoding='utf-8') as f:
            raw_text = f.read().strip()
            
        cleaned_text = clean_and_format_caption(raw_text)
        
        out_txt_path = os.path.join(out_captions_dir, base_name)
        with open(out_txt_path, 'w', encoding='utf-8') as f:
            f.write(cleaned_text + '\n')
            
        record = {
            "file_name": img_filename,
            "text": cleaned_text,
            "raw_caption": raw_text,
            "image_id": img_id
        }
        metadata_records.append(record)
        
    with open(metadata_path, 'w', encoding='utf-8') as f:
        for rec in metadata_records:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            
    print(f"Generated {len(metadata_records)} entries in {metadata_path}")
    print(f"Saved {len(raw_files)} cleaned caption files in {out_captions_dir}")
    
    # Audit checks
    truncated_count = sum(1 for r in metadata_records if not r['text'].endswith(('.', '!', '?')))
    avg_words = sum(len(r['text'].split()) for r in metadata_records) / len(metadata_records)
    print(f"\nAudit Summary:")
    print(f"- Total records: {len(metadata_records)}")
    print(f"- Unfinished/truncated terminal sentences: {truncated_count} (Must be 0)")
    print(f"- Average caption length: {avg_words:.1f} words")
    print(f"- Sample entry 1:\n  {metadata_records[0]['text']}")
    print(f"- Sample entry 6:\n  {metadata_records[5]['text']}")
    print(f"- Sample entry 10:\n  {metadata_records[9]['text']}")

if __name__ == '__main__':
    main()
