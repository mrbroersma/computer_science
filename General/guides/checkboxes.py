# Usage: python3 -I chkreq.py <saved read_doc json>  -> prints {"rev":..., "requests":[...]}
# Paragraphs whose text starts with "☐ " (in body or table cells) become BULLET_CHECKBOX; also pageless + 36pt margins.
import json, sys, re
d = json.load(open(sys.argv[1]))
d = d.get('content', d)
body = d['tabs'][0]['documentTab']['body']['content'] if 'tabs' in d else d['body']['content']
paras = []
def walk(elems):
    for e in elems:
        if 'paragraph' in e:
            p = e['paragraph']
            t = ''.join(x.get('textRun', {}).get('content', '') for x in p['elements'])
            paras.append((e['startIndex'], e['endIndex'], t, 'bullet' in p))
        elif 'table' in e:
            for row in e['table']['tableRows']:
                for c in row['tableCells']:
                    walk(c['content'])
walk(body)
paras.sort()
runs, cur = [], None
for s, e, t, b in paras:
    box = t.startswith('☐ ')
    if (box or re.match(r'Step \d+\.', t)) and not b:
        if cur and cur[1] == s:
            cur[1] = e
        else:
            cur = [s, e, []]; runs.append(cur)
        if box: cur[2].append(s)
    else:
        cur = None
reqs = []
for s, e, starts in sorted(runs, key=lambda r: -r[0]):
    reqs.append({'createParagraphBullets': {'range': {'startIndex': s, 'endIndex': e - 1 if e - 1 > s else e}, 'bulletPreset': 'BULLET_CHECKBOX'}})
    for st in sorted(starts, reverse=True):
        reqs.append({'deleteContentRange': {'range': {'startIndex': st, 'endIndex': st + 2}}})
# order: within each run, bullets are created before deleting text — indices of that run still valid because
# later runs (higher index) are handled first. Bullet creation doesn't change indices.
reqs.append({'updateDocumentStyle': {'documentStyle': {'documentFormat': {'documentMode': 'PAGELESS'},
    'marginLeft': {'magnitude': 36, 'unit': 'PT'}, 'marginRight': {'magnitude': 36, 'unit': 'PT'},
    'marginTop': {'magnitude': 36, 'unit': 'PT'}, 'marginBottom': {'magnitude': 36, 'unit': 'PT'}},
    'fields': 'documentFormat,marginLeft,marginRight,marginTop,marginBottom'}})
print(json.dumps({'rev': d['revisionId'], 'runs': len(runs), 'boxes': sum(len(r[2]) for r in runs), 'requests': reqs}))
