"""Tighter rules on the round-3 search (RG 2026-12-24 "search for the missed glued joins"), with pieces of a hyphenated
line break left out:
  A  a ъ inside a word followed by anything but е/ю/я/ѣ/ё (pre-reform ъ marks a word end there: «Въэто», «сънея»);
  B  и/а glued onto a word the reviews use (rare whole word): «ипроч.», «асамъ»;
  C  a common word (100+) glued onto another word (10+), the left part not a prefix: «онапредлагаетъ», «своегосына».
Writes candidates_tight.csv for triage."""
import csv, re, collections
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
L = 'а-яѣіъьйѳѵё'
rows = list(csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')))
FIELDS = ('text', 'caption_text')
word = re.compile(rf'(?<![{L}])([{L}]+)(?![{L}])', re.I)
freq = collections.Counter()
for r in rows:
    for f in FIELDS:
        for m in word.finditer(r.get(f) or ''): freq[m.group(1).lower()] += 1
PREFIX = {'не', 'на', 'по', 'за', 'при', 'до', 'о', 'у', 'об', 'объ', 'от', 'отъ', 'под', 'подъ', 'над', 'надъ', 'пере',
          'вы', 'раз', 'разъ', 'без', 'безъ', 'все', 'про', 'пред', 'со', 'съ', 'въ', 'из', 'изъ', 'вз', 'вос', 'ни', 'со'}
inner_hard = re.compile(r'ъ(?=[^еюяѣё\W\d_])', re.I)
out = []
for r in rows:
    for f in FIELDS:
        t = r.get(f) or ''
        for m in word.finditer(t):
            w = m.group(1); lw = w.lower(); s, e = m.start(1), m.end(1)
            if t[max(0, s - 2):s] in ('-\n', '-') or t[e:e + 1] == '-': continue   # piece of a hyphenated break
            rule = ''
            mm = inner_hard.search(lw[:-1])
            if mm: rule = 'A'; split = lw[:mm.end()] + '|' + lw[mm.end():]
            elif lw[0] in 'иа' and freq[lw] <= 2 and freq[lw[1:]] >= 5 and len(lw) >= 4: rule = 'B'; split = lw[0] + '|' + lw[1:]
            else:
                for k in range(3, len(lw) - 2):
                    a, b = lw[:k], lw[k:]
                    if a not in PREFIX and freq[a] >= 100 and freq[b] >= 10 and freq[lw] <= 2:
                        rule = 'C'; split = a + '|' + b; break
            if rule:
                out.append({'rule': rule, 'block_id': r['block_id'], 'field': f, 'offset': s, 'word': w, 'freq': freq[lw],
                            'split': split, 'context': t[max(0, s - 25):e + 20].replace('\n', '⏎')})
with open(HERE / 'candidates_tight.csv', 'w', newline='', encoding='utf-8') as fh:
    wr = csv.DictWriter(fh, fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
print(collections.Counter(o['rule'] for o in out))
