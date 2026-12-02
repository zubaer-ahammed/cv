"""Build the ATS and designed CV HTML from cv.json."""
import json, html, base64, os
D = json.load(open('cv.json'))
e = html.escape
ACC = '#2B633E'

def links_line(sep=' · '):
    return sep.join(e(x) for x in D['links'])

# ---------------- ATS (single column, US Letter, real text) ----------------
ats = f'''<!doctype html><html><head><meta charset="utf-8"><title>{e(D['name'])} CV</title><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet"><style>
@page {{ size: Letter; margin: 0.5in 0.62in; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Sora, "Helvetica Neue", Arial, sans-serif; color:#152B20; font-size:9.6pt; line-height:1.45; margin:0; }}
h1 {{ font-family: Syne, Sora, Arial, sans-serif; font-size:24pt; font-weight:800; letter-spacing:-.3px; margin:0; color:#0E1412; }}
.title {{ color:{ACC}; font-weight:600; font-size:12pt; margin:2px 0 4px; }}
.contact {{ color:#435B4B; font-size:9.6pt; }}
h2 {{ font-family: Syne, Sora, Arial, sans-serif; color:#0E1412; font-size:13pt; font-weight:700; margin:14px 0 6px; padding-bottom:3px; border-bottom:1.5px solid {ACC}; page-break-after:avoid; }}
p {{ margin:0 0 6px; }}
.job {{ margin:0 0 7px; page-break-inside:avoid; }}
.row {{ display:flex; justify-content:space-between; gap:12px; }}
.row b {{ color:#0E1412; font-weight:600; }}
.dates {{ color:#435B4B; white-space:nowrap; }}
ul {{ margin:3px 0 0; padding-left:18px; }} li {{ margin:2px 0; }}
.proj {{ margin:0 0 5px; page-break-inside:avoid; }}
.muted {{ color:#435B4B; }}
.sk {{ margin:2px 0; }}
</style></head><body>
<h1>{e(D['name'])}</h1>
<div class="title">{e(D['title'])}</div>
<div class="contact">{e(D['location'])} · {e(D['phone'])} · {e(D['email'])}<br>{links_line()}</div>
<h2>Profile</h2>
{''.join(f'<p>{e(p)}</p>' for p in D['profile'])}
<h2>Experience</h2>
''' + ''.join(f'''<div class="job"><div class="row"><span><b>{e(j['role'])} — {e(j['org'])}</b>{(' <span class="muted">· ' + e(j['where']) + '</span>') if j['where'] else ''}</span><span class="dates">{e(j['dates'])}</span></div>
<ul>{''.join(f'<li>{e(b)}</li>' for b in j['bullets'])}</ul></div>''' for j in D['experience']) + f'''
<h2>Selected Projects</h2>
''' + ''.join(f'''<div class="proj"><div class="row"><span><b>{e(p['name'])}</b> <span class="muted">· {e(p['link'])}</span></span><span class="dates">{e(p['stack'])}</span></div><div>{e(p['text'])}</div></div>''' for p in D['projects']) + f'''
<h2>Technical Skills</h2>
''' + ''.join(f'<div class="sk"><b>{e(k)}:</b> {e(v)}</div>' for k, v in D['skills']) + f'''
<h2>Education</h2>
''' + ''.join(f'<div class="row"><span><b>{e(a)}</b> <span class="muted">— {e(b)}</span></span><span class="dates">{e(c)}</span></div>' for a, b, c in D['education']) + f'''
<h2>Certifications</h2>
''' + ''.join(f'<div class="row"><span><b>{e(a)}</b> <span class="muted">— {e(b)}</span></span><span class="dates">{e(c)}</span></div>' for a, b, c in D['certifications']) + f'''
<h2>Languages</h2>
<div>{' · '.join(f'{e(a)} ({e(b)})' for a, b in D['languages'])}</div>
</body></html>'''
open('ats.html', 'w').write(ats)

# ---------------- Designed (two column, A4, photo) ----------------
photo = base64.b64encode(open('photo.jpg', 'rb').read()).decode()
skill_groups = ''.join(
    f'<div class="sg"><div class="sgh">{e(k)}</div><div class="chips">' +
    ''.join(f'<span class="chip{" hot" if k=="AI & LLMs" else ""}">{e(s.strip())}</span>' for s in split_items(v)) +
    '</div></div>' for k, v in D['skills']) if False else ''

def split_items(v):
    out, depth, cur = [], 0, ''
    for ch in v:
        if ch == '(':
            depth += 1
        if ch == ')':
            depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur.strip()); cur = ''
        else:
            cur += ch
    if cur.strip(): out.append(cur.strip())
    return out

skill_groups = ''.join(
    f'<div class="sg"><div class="sgh">{e(k)}</div><div class="chips">' +
    ''.join(f'<span class="chip{" hot" if k == "AI & LLMs" else ""}">{e(s)}</span>' for s in split_items(v)) +
    '</div></div>' for k, v in D['skills'])

des = f'''<!doctype html><html><head><meta charset="utf-8"><title>{e(D['name'])} CV (designed)</title><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet"><style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing:border-box; }}
html,body {{ margin:0; }}
body {{ font-family: Sora, "Helvetica Neue", Arial, sans-serif; color:#152B20; font-size:8.9pt; line-height:1.42; }}
.page {{ display:flex; min-height:297mm; }}
.sidebg {{ position:fixed; left:0; top:0; bottom:0; width:72mm; background:#EFF1E7; z-index:-1; }}
.side, .main {{ -webkit-box-decoration-break:clone; box-decoration-break:clone; }}
.side {{ width:72mm; padding:12mm 7mm 10mm 9mm; }}
.main {{ flex:1; padding:12mm 10mm 10mm 9mm; }}
.main .band ~ * {{ }}
.photo {{ width:44mm; height:44mm; border-radius:50%; border:3px solid {ACC}; overflow:hidden; margin:0 auto 7mm; }}
.photo img {{ width:100%; height:100%; object-fit:cover; display:block; }}
.sh {{ font-family: Syne, Sora, sans-serif; color:#0E1412; font-weight:700; font-size:11pt; border-bottom:1px solid #B8C7B5; padding-bottom:3px; margin:5mm 0 3mm; }}
.side p {{ margin:0 0 2.5mm; }}
.kv {{ display:flex; justify-content:space-between; margin:1.2mm 0; }} .kv span:last-child {{ color:{ACC}; }}
.band {{ background:#0E1412; color:#fff; margin:-12mm -10mm 6mm -9mm; padding:12mm 10mm 8mm 9mm; }}
.band h1 {{ font-family: Syne, Sora, sans-serif; margin:0; font-size:27pt; letter-spacing:-.4px; font-weight:800; color:#EDF1E9; }}
.band .tag {{ font-family: "SF Mono", Menlo, monospace; font-size:7.6pt; letter-spacing:1.5px; text-transform:uppercase; color:#ABB8AD; margin-top:2.2mm; }}
.band .t {{ color:#C5ED9A; font-weight:600; font-size:11.5pt; margin-top:2mm; }}
.mh {{ font-family: Syne, Sora, sans-serif; color:#0E1412; font-weight:700; font-size:13pt; border-bottom:1.2px solid #B8C7B5; padding-bottom:3px; margin:5mm 0 3mm; page-break-after:avoid; }}
.job {{ margin:0 0 3.2mm; page-break-inside:avoid; }}
.jr {{ display:flex; justify-content:space-between; font-weight:800; font-size:10pt; }} .jr span:last-child {{ color:#5A6662; font-weight:500; font-size:8.8pt; }}
.org {{ color:{ACC}; font-weight:700; font-size:9pt; margin-bottom:1mm; }}
ul {{ margin:0; padding-left:4.2mm; }} li {{ margin:.6mm 0; }}
.proj {{ margin:0 0 2.6mm; page-break-inside:avoid; }}
.pr {{ display:flex; justify-content:space-between; gap:3mm; }} .pr b {{ font-size:9.6pt; }} .pr span {{ color:{ACC}; font-weight:600; font-size:8.4pt; }}
.stack {{ color:#5A6662; font-size:8.2pt; margin:.4mm 0 .6mm; }}
.sg {{ margin:0 0 2.2mm; }} .sgh {{ font-weight:800; font-size:8.6pt; margin-bottom:1mm; }}
.chips {{ display:flex; flex-wrap:wrap; gap:1.2mm; }}
.chip {{ border:1px solid #B8C7B5; border-radius:99px; padding:.4mm 2.2mm; font-size:7.6pt; background:#fff; }}
.chip.hot {{ background:#E4F5CF; border-color:{ACC}; font-weight:700; }}
.ed {{ display:flex; justify-content:space-between; gap:3mm; margin:1.2mm 0; }} .ed span:last-child {{ color:#5A6662; white-space:nowrap; }}
a {{ color:inherit; text-decoration:none; }}
</style></head><body><div class="sidebg"></div><div class="page">
<aside class="side">
<div class="photo"><img src="data:image/jpeg;base64,{photo}"></div>
<div class="sh">Profile</div>
{''.join(f'<p>{e(p)}</p>' for p in D['profile'])}
<div class="sh">Contact</div>
<p>{e(D['phone'])}</p><p>{e(D['email'])}</p>{''.join(f'<p>{e(l)}</p>' for l in D['links'])}<p>{e(D['location'])}</p>
<div class="sh">Technical Skills</div>
{skill_groups}
<div class="sh">Languages</div>
{''.join(f'<div class="kv"><span>{e(a)}</span><span>{e(b)}</span></div>' for a, b in D['languages'])}
<div class="sh">References</div>
<p>{e(D['references'])}</p>
</aside>
<main class="main">
<div class="band"><h1>{e(D['name'])}</h1><div class="t">{e(D['title'])}</div><div class="tag">Applied AI · Thoughtful engineering</div></div>
<div class="mh">Experience</div>
''' + ''.join(f'''<div class="job"><div class="jr"><span>{e(j['role'])}</span><span>{e(j['dates'])}</span></div><div class="org">{e(j['org'])}{(' · ' + e(j['where'])) if j['where'] else ''}</div><ul>{''.join(f'<li>{e(b)}</li>' for b in j['bullets'])}</ul></div>''' for j in D['experience']) + '''
<div class="mh">Selected Projects</div>
''' + ''.join(f'''<div class="proj"><div class="pr"><b>{e(p['name'])}</b><span>{e(p['link'])}</span></div><div class="stack">{e(p['stack'])}</div><div>{e(p['text'])}</div></div>''' for p in D['projects']) + '''
<div class="mh">Education</div>
''' + ''.join(f'<div class="ed"><span><b>{e(a)}</b> — {e(b)}</span><span>{e(c)}</span></div>' for a, b, c in D['education']) + '''
<div class="mh">Certifications</div>
''' + ''.join(f'<div class="ed"><span><b>{e(a)}</b> — {e(b)}</span><span>{e(c)}</span></div>' for a, b, c in D['certifications']) + '''
</main></div></body></html>'''
open('designed.html', 'w').write(des)
print('ok')
