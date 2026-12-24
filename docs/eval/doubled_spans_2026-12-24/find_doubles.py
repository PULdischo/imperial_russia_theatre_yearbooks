"""Find spans of 1-15 words (compared without case or punctuation) stored twice in a row in the review text (RG 2026-12-24 "Search the doubles").
The 2026-11-30 sweep (docs/eval/repeated_spans_2026-11-30/) took only runs of three or more. A double can be genuine
(«очень, очень», a name in two lists), so every hit is a candidate for a reading on the scan, not a slip.
Reads production outputs/reviews/merged_full/review_block.csv; writes candidates.csv here."""
import csv, re
from pathlib import Path
HERE = Path(__file__).parent
TOK = re.compile(r'\S+')
NORM = lambda w: re.sub(r'[^\w]', '', w.lower())   # compare words without case or punctuation
out = []
for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')):
    for field in ('text', 'caption_text'):
        t = r.get(field) or ''
        toks = [(m.start(), m.end(), m.group()) for m in TOK.finditer(t)]
        n = len(toks); i = 0
        while i < n:
            hit = None
            for k in range(15, 0, -1):          # longest span first
                if i + 2 * k > n: continue
                a = [NORM(x[2]) for x in toks[i:i + k]]; b = [NORM(x[2]) for x in toks[i + k:i + 2 * k]]
                if a == b and all(a):
                    span = t[toks[i][0]:toks[i + k - 1][1]]
                    if len(re.sub(r'\W', '', span)) >= 4:   # skip «и и», «1) 1)», bare punctuation
                        hit = (k, span); break
            if hit:
                k, span = hit
                s, e = toks[i][0], toks[i + 2 * k - 1][1]
                out.append({'block_id': r['block_id'], 'page_id': r['page_id'], 'field': field, 'n_words': k,
                            'span': span, 'doubled': t[s:e], 'context': t[max(0, s - 60):e + 60].replace('\n', ' / ')})
                i += 2 * k
            else:
                i += 1
with open(HERE / 'candidates.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['cand_id', 'block_id', 'page_id', 'field', 'n_words', 'span', 'doubled', 'context']); w.writeheader()
    for j, r in enumerate(out, 1): w.writerow({'cand_id': f'D{j:03d}', **r})
print(len(out), 'candidates on', len({r["page_id"] for r in out}), 'pages')
