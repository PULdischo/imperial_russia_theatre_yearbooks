"""Parse a tally's role passage into (work, role, count) triples, the shape of raw named_work credits."""
import re
CNT = r"[\d]+(?:[.,]\d+)?|\.\d+"
def passage(cst):
    t = cst or ""; i = t.find("числ")
    if i < 0: i = t.find("чис")
    if i >= 0:
        j = t.find(":", i); return t[j + 1:] if j >= 0 else t[i + 5:]
    return t if "(" in t else ""
def num(c):
    c = c.replace(",", ".")
    return float(c) if c else None
def parse(cst):
    p = re.split(r"\bВсего\b", passage(cst))[0]; out = []
    for m in re.finditer(r"([^;()]*?)\s*\(([^()]*?)(?:\)|\.?\s*$)", p):
        title = re.sub(r"^[\s.,;:]+|[\s.,;:]+$", "", m.group(1)); title = re.sub(r"^оп\.\s*", "", title)
        inner = m.group(2).strip()
        segs = list(re.finditer(r"\s*(.+?)\s*[—–-]+\s*(" + CNT + r")\s*(?:[,.;]\s*|$)", inner))
        if segs and "".join(s.group(0) for s in segs).strip() == inner.strip():
            for s in segs: out.append((title, s.group(1).strip(), num(s.group(2))))
        else: out.append((title, inner, None))
    return out
