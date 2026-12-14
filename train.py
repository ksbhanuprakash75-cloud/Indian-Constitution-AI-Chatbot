"""Fit a word TF-IDF retrieval model on bilingual school topic labels."""
import json, math, re, hashlib
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'lessons.txt'
MODEL = ROOT / 'index.json'
def tokens(s):
    return set(re.findall('[a-z0-9]+|[ಀ-೿]+',s.lower()))

def train():
    docs = []
    for line in DATA.read_text('utf8').splitlines():
        _, ref, tags, en, kn = line.split('|')
        assert en and kn
        docs.append(sorted(tokens(ref+' '+tags)))
    counts = Counter(t for d in docs for t in d)
    idf = {t:round(1+math.log((1+len(docs))/(n+1)),5) for t,n in counts.items()}
    model = dict(docs=docs,idf=idf,sha=hashlib.sha256(DATA.read_bytes()).hexdigest())
    MODEL.write_text(json.dumps(model,ensure_ascii=False),'utf8')
    return model

if __name__ == '__main__':
    print('Indexed',len(train()['docs']),'topics')
