# -*- coding: utf-8 -*-
"""
Verification and QA script for translated pages 9, 10, 11, 12
"""
import json

pages = [9, 10, 11, 12]

for p in pages:
    raw_path = f"d:/Project_3/research/translation/raw_pages/page_{p:02d}.json"
    trans_path = f"d:/Project_3/research/translation/translated_pages/page_{p:02d}_trans.json"
    
    with open(raw_path, 'r', encoding='utf-8') as f:
        raw = json.load(f)
    with open(trans_path, 'r', encoding='utf-8') as f:
        trans = json.load(f)
        
    print(f"=== PAGE {p} QA ===")
    assert len(raw['blocks']) == len(trans['blocks']), f"Block count mismatch on page {p}"
    assert raw['page_num'] == trans['page_num']
    assert raw['rect'] == trans['rect']
    
    for r_b, t_b in zip(raw['blocks'], trans['blocks']):
        assert r_b['block_no'] == t_b['block_no']
        assert r_b['bbox'] == t_b['bbox']
        
        flags = []
        if t_b.get('is_heading'):
            flags.append("HEADING")
        if t_b.get('is_caption'):
            flags.append("CAPTION")
        if t_b.get('skip'):
            flags.append("SKIP")
            
        flag_str = f"[{', '.join(flags)}]" if flags else "[CONTENT]"
        print(f"Block {t_b['block_no']:02d} {flag_str}:")
        print(f"  EN: {r_b['text'].strip()[:80]}...")
        print(f"  VI: {t_b['translated_text'].strip()[:80]}...")
    print()
