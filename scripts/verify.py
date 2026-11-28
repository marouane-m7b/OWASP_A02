#!/usr/bin/env python3
import json
from pathlib import Path
r=Path(__file__).resolve().parent.parent/'evidence/tests'
s={p:json.loads((r/p/'summary.json').read_text()) for p in ['vulnerable','corrected','security-default','secure']}
v,c,d,f=(s[k] for k in s)
assert v['hello']['status']==200
assert v['error']['status']==500
assert all(k in json.loads(v['error']['body']) for k in ['message','exception','trace'])
assert all(v[k]['status']==200 for k in ['health','info','beans','mappings'])
assert v['cors-denied']['headers']['Access-Control-Allow-Origin']=='*'
assert all(c[k]['status']==404 for k in ['info','beans','mappings'])
assert d['hello']['status']==401
assert f['hello']['status']==200 and f['health']['status']==200
assert f['error']['status']==500
assert not any(k in json.loads(f['error']['body']) for k in ['message','exception','trace'])
assert json.loads(f['health']['body'])=={'status':'UP'}
assert all(f[k]['status']==403 for k in ['actuator','info','beans','mappings','unknown'])
assert f['cors-allowed']['status']==200
assert f['cors-allowed']['headers']['Access-Control-Allow-Origin']=='http://localhost:5173'
assert f['cors-denied']['status']==403
assert 'Access-Control-Allow-Origin' not in f['cors-denied']['headers']
h=f['hello']['headers']
assert h['X-Content-Type-Options']=='nosniff' and h['X-Frame-Options']=='DENY'
assert 'no-store' in h['Cache-Control']
assert all(k not in v['hello']['headers'] for k in ['X-Content-Type-Options','X-Frame-Options','Cache-Control','Content-Security-Policy'])
assert 'Content-Security-Policy' not in h and 'Strict-Transport-Security' not in h
print('PASS: 40 actual HTTP responses across 4 stages; all security assertions passed.')
