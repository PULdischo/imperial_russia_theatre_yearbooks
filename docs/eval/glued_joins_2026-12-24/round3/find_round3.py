"""Glued joins round 3 (RG 2026-12-24 "search for the missed glued joins"): joins rounds 1-2 could not see because no
capital letter marks them. (a) a rare word that splits into two words the reviews use often («ивоспитанницы» = и +
воспитанницы); (b) a comma, semicolon or colon with a letter straight after it. Verse blocks included. Reads production
review_block.csv; writes candidates_split.csv and candidates_punct.csv here, for triage."""
import csv, re, collections
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
L = 'а-яѣіъьйѳѵё'
rows = list(csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')))
FIELDS = ('text', 'caption_text')
word = re.compile(rf'(?<![{L}\-])([{L}]+)(?![{L}\-])', re.I)
freq = collections.Counter()
for r in rows:
    for f in FIELDS:
        for m in word.finditer(r.get(f) or ''): freq[m.group(1).lower()] += 1
SHORT = {'и', 'въ', 'съ', 'къ', 'о', 'у', 'а', 'не', 'на', 'по', 'за', 'изъ', 'отъ', 'до', 'же', 'ни', 'но', 'что', 'какъ',
         'бы', 'ли', 'для', 'его', 'ея', 'ихъ', 'это', 'всѣ', 'былъ', 'была', 'было', 'были', 'онъ', 'она', 'при', 'безъ', 'подъ'}
out = []
for r in rows:
    for f in FIELDS:
        t = r.get(f) or ''
        for m in word.finditer(t):
            w = m.group(1); lw = w.lower()
            if len(lw) < 5 or freq[lw] > 2: continue
            best = None
            for k in range(1, len(lw)):
                a, b = lw[:k], lw[k:]
                fa, fb = freq[a], freq[b]
                ok_a = a in SHORT or (len(a) >= 3 and fa >= 5)
                ok_b = len(b) >= 3 and fb >= 3
                if ok_a and ok_b:
                    s = min(fa, 50) * min(fb, 50)
                    if not best or s > best[0]: best = (s, a, b, fa, fb)
            if best:
                j = m.start(1)
                out.append({'block_id': r['block_id'], 'field': f, 'offset': j, 'word': w, 'freq': freq[lw],
                            'split': best[1] + '|' + best[2], 'fa': best[3], 'fb': best[4], 'score': best[0],
                            'context': t[max(0, j - 25):m.end(1) + 20].replace('\n', '⏎')})
out.sort(key=lambda x: -x['score'])
with open(HERE / 'candidates_split.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
pun = re.compile(rf'([{L}])([,;:])([{L}])', re.I)
outp = []
for r in rows:
    for f in FIELDS:
        t = r.get(f) or ''
        for m in pun.finditer(t):
            j = m.start(3)
            outp.append({'block_id': r['block_id'], 'field': f, 'offset': j,
                         'context': t[max(0, j - 30):j + 25].replace('\n', '⏎')})
with open(HERE / 'candidates_punct.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(outp[0])); w.writeheader(); w.writerows(outp)
print(len(out), 'split candidates;', len(outp), 'punctuation candidates')
