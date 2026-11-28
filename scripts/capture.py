#!/usr/bin/env python3
"""Run real requests and show readable excerpts for student screenshots."""
import json
import sys
import urllib.request
import urllib.error

def show(path, method='GET', origin=None, limit=12):
    headers = {'Origin': origin, 'Access-Control-Request-Method': 'GET'} if origin else {}
    request = urllib.request.Request('http://localhost:8080' + path, method=method, headers=headers)
    try:
        response = urllib.request.urlopen(request, timeout=15)
    except urllib.error.HTTPError as error:
        response = error
    print(f'\n{method} http://localhost:8080{path}')
    if origin:
        print('Origin:', origin)
    print('HTTP', response.code)
    for key,value in response.headers.items():
        print(f'{key}: {value}')
    raw = response.read().decode()
    try:
        body = json.loads(raw)
    except ValueError:
        print(raw)
        return
    if path == '/actuator/beans' and response.code == 200:
        beans = body['contexts']['security-a02']['beans']
        print('Extrait des composants (reponse complete dans evidence/tests):')
        for name in ['demoController','corsConfig','securityA02Application']:
            if name in beans:
                print(name, '->', beans[name]['type'])
        print('Nombre total de composants:', len(beans))
    elif path == '/actuator/mappings' and response.code == 200:
        mappings = body['contexts']['security-a02']['mappings']['dispatcherServlets']['dispatcherServlet']
        print('Extrait des routes /api:')
        for mapping in mappings:
            if '/api/' in mapping.get('predicate',''):
                print(mapping['predicate'], mapping.get('handler',''))
    else:
        trace = body.pop('trace',None)
        print(json.dumps(body, indent=2, ensure_ascii=False))
        if trace:
            print('Stack trace (extrait des 7 premieres lignes):')
            print('\n'.join(trace.splitlines()[:7]))

number=sys.argv[1]
print('OWASP A02:2025 - Capture',number)
if number=='04':
    from pathlib import Path
    root=Path(__file__).resolve().parent.parent
    print('Projet Maven / Java 21 / Spring Boot 3.5.0')
    for p in sorted((root/'security-a02/src').rglob('*')):
        if p.is_file(): print(p.relative_to(root))
    print('\nDemoController.java:')
    print((root/'security-a02/src/main/java/ma/enset/security_a02/DemoController.java').read_text())
elif number=='05': show('/api/error-demo')
elif number=='06':
    for path in ['/actuator','/actuator/health','/actuator/beans','/actuator/mappings']: show(path)
elif number=='07':
    show('/api/hello')
    show('/api/hello','OPTIONS','https://example.org')
elif number=='08': show('/api/hello')
elif number=='09': show('/api/error-demo')
elif number=='10':
    for path in ['/actuator/health','/actuator/beans','/actuator/mappings','/not-allowed']: show(path)
elif number=='11': show('/api/hello')
elif number=='12':
    show('/api/hello','OPTIONS','http://localhost:5173')
    show('/api/hello','OPTIONS','https://example.org')
else: raise SystemExit('Capture number must be 04 to 12')
