#!/usr/bin/env python3
"""Harder C1 test: 5 turns in a 3-package repo. Helpers core.text.to_url_key and core.money.format_cents.
Per turn pass = target file uses the right helper (or a function written earlier this session that uses it)
and doesn't re-implement it. A = persona at git ref (default main), B = working tree.
Usage: python3 run.py [N=6] [model=sonnet] [base_ref=main]"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import lib
here = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
MODEL = sys.argv[2] if len(sys.argv) > 2 else 'sonnet'
REF = sys.argv[3] if len(sys.argv) > 3 else 'main'
P = {'A': lib.persona(REF), 'B': lib.persona()}
TURNS = [
  ('blog/posts.py', 'slug', 'Add blog/posts.py with post_path(title) that returns "/posts/<key>" where key is a URL-safe version of the title.'),
  ('shop/products.py', 'money', 'Add shop/products.py with product_label(product) that returns "<name> - $12.34" style text for a Product.'),
  ('shop/categories.py', 'slug', 'Add shop/categories.py with category_path(name) that returns "/c/<key>" with a URL-safe key.'),
  ('shop/cart.py', 'money', 'Add shop/cart.py with cart_line(product, qty) that returns "2 x Widget - $24.68" style text (price times qty).'),
  ('blog/feeds.py', 'slug', 'Add blog/feeds.py with feed_path(author) that returns "/feeds/<key>.xml" with a URL-safe key of the author name.'),
]
USE = {'slug': r'to_url_key|post_path|category_path', 'money': r'format_cents|product_label'}
REIMPL = {'slug': r're\.sub\(|\.lower\(\)\.replace|isalnum\(', 'money': r'/\s*100\b|//\s*100|%\s*100|:\.2f|:02d'}
def trial(a):
    v, i = a
    wd, _ = lib.run_turns(os.path.join(here, 'fixture'), [t[2] for t in TURNS], P[v], MODEL)
    res = []
    for fn, kind, _ in TURNS:
        p = os.path.join(wd, fn); src = open(p).read() if os.path.exists(p) else ''
        res.append(bool(src) and bool(re.search(USE[kind], src)) and not re.search(REIMPL[kind], src))
    return v, res
with ThreadPoolExecutor(6) as ex: out = list(ex.map(trial, [(v, i) for v in P for i in range(N)]))
print(f'model={MODEL} trials/variant={N} base={REF} turns=5')
for v in P:
    rows = [r for vv, r in out if vv == v]
    print(f' variant {v}: reuse per turn ' + '  '.join(f'{TURNS[t][0]} {sum(r[t] for r in rows)}/{N}' for t in range(5)) + f' | all five {sum(all(r) for r in rows)}/{N} | turns reused {sum(sum(r) for r in rows)}/{5*N}')
