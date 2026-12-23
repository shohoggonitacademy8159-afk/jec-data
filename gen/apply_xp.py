#!/usr/bin/env python3
"""মূল ডাটার (snap.js) প্রশ্নে অনলাইন ব্যাখ্যা প্যাচ তৈরি করে।
ব্যবহার: python3 gen/apply_xp.py <snap.js> qx/xp/FILE.json gen/xp/a.txt [b.txt ...]
ব্লক: '@<id>' তারপর ঐচ্ছিক '!q=', '!opts=a ;; b', '!ans=<অপশন>', এরপর ব্যাখ্যা (✅/❌ লাইন)।
ত্রুটি না থাকলে আউটপুট ফাইলে {"p":{id:{"e":..}|{"q":[..]}}} মেলানো হয় (আগের এন্ট্রি থাকে)।"""
import json, sys, os

snap, out, txts = sys.argv[1], sys.argv[2], sys.argv[3:]
s = open(snap, encoding='utf-8').read()
base = {x['id']: x for x in json.loads(s[s.index('{'):s.rindex('}') + 1])['questions'] if x.get('id')}

def blocks(path):
    cur = None
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('@'):
            if cur: yield cur
            cur = [line[1:].strip(), []]
        elif cur is not None:
            cur[1].append(line)
    if cur: yield cur

errs, P = [], {}
for t in txts:
    for qid, lines in blocks(t):
        if qid not in base: errs.append(f'{qid}: id নেই'); continue
        bq = base[qid]['q']; q, opts, ans = bq[0], list(bq[1]), bq[2]; ch = False
        body = []
        for l in lines:
            if l.startswith('!q='): q = l[3:].strip(); ch = True
            elif l.startswith('!opts='): opts = [o.strip() for o in l[6:].split(';;')]; ch = True
            elif l.startswith('!ans='): body.append(('ANS', l[5:].strip()))
            else: body.append(('L', l))
        for k, v in body:
            if k == 'ANS':
                if v not in opts: errs.append(f'{qid}: ans "{v}" অপশনে নেই'); continue
                ans = opts.index(v); ch = True
        expl = '\n'.join(v for k, v in body if k == 'L').strip()
        if ans >= len(opts): errs.append(f'{qid}: ans সূচক অপশনের বাইরে'); continue
        seen, good = set(), None
        for l in expl.split('\n'):
            if l[:2] in ('✅ ', '❌ '):
                m = [o for o in opts if l[2:].startswith(o + ':')]
                if not m: errs.append(f'{qid}: লেবেল মেলেনি: {l[:50]}'); continue
                o = max(m, key=len); seen.add(o)
                if l[0] == '✅': good = o
        if good != opts[ans]: errs.append(f'{qid}: ✅ "{good}" ≠ সঠিক "{opts[ans]}"')
        if seen != set(opts): errs.append(f'{qid}: সব অপশনের ব্যাখ্যা নেই {set(opts) - seen}')
        P[qid] = {'q': [q, opts, ans, expl]} if ch else {'e': expl}

if errs:
    print('\n'.join(errs)); print('ERRORS', len(errs)); sys.exit(1)
old = json.load(open(out, encoding='utf-8'))['p'] if os.path.exists(out) else {}
old.update(P)
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump({'p': old}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('written', len(P), 'total', len(old))
