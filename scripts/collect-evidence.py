#!/usr/bin/env python3
"""Collect actual HTTP responses from the currently running lab stage."""
import json
import sys
import urllib.request
import urllib.error
from pathlib import Path

root = Path(__file__).resolve().parent.parent
stage = sys.argv[1]
dest = root / 'evidence' / 'tests' / stage
dest.mkdir(parents=True, exist_ok=True)
checks = [
    ('hello', '/api/hello', {}),
    ('error', '/api/error-demo', {}),
    ('actuator', '/actuator', {}),
    ('health', '/actuator/health', {}),
    ('info', '/actuator/info', {}),
    ('beans', '/actuator/beans', {}),
    ('mappings', '/actuator/mappings', {}),
    ('unknown', '/not-allowed', {}),
    ('cors-allowed', '/api/hello', {'Origin': 'http://localhost:5173', 'Access-Control-Request-Method': 'GET'}),
    ('cors-denied', '/api/hello', {'Origin': 'https://example.org', 'Access-Control-Request-Method': 'GET'}),
]
summary = {}
for name, path, headers in checks:
    method = 'OPTIONS' if name.startswith('cors-') else 'GET'
    req = urllib.request.Request('http://127.0.0.1:8080' + path, headers=headers, method=method)
    try:
        response = urllib.request.urlopen(req, timeout=15)
    except urllib.error.HTTPError as error:
        response = error
    body = response.read().decode('utf-8')
    h = dict(response.headers)
    if 'Set-Cookie' in h:
        h['Set-Cookie'] = '[REDACTED]'
    raw = f'{method} {path}\n' + ''.join(f'{k}: {v}\n' for k,v in headers.items())
    raw += f'\nHTTP/1.1 {response.code}\n' + ''.join(f'{k}: {v}\n' for k,v in h.items()) + '\n' + body + '\n'
    (dest / (name + '.http')).write_text(raw)
    summary[name] = {'status': response.code, 'headers': h, 'body': body}
(dest / 'summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))
print(stage + ': ' + ', '.join(f'{n}={v["status"]}' for n,v in summary.items()))
