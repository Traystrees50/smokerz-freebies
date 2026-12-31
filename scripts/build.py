#!/usr/bin/env python3
"""Regenerate index.html from data/freebies.json. No secrets, no claiming."""
import json, html, collections, pathlib, datetime
ROOT=pathlib.Path(__file__).resolve().parent.parent
rows=json.loads((ROOT/'data/freebies.json').read_text())
REMOVED={'pulsz','winera','sweepspot','blonderabbit','growroll','spinbazz'}
rows=[r for r in rows if r.get('status') not in ('excluded-signup','example') and not any(x in (r.get('casino','')+r.get('url','')).lower() for x in REMOVED)]
SIGNUP={'Stake.com':'https://stake.com/?c=SELFMADE','Stake.us':'https://www.stake.us/?c=selfmade','Shuffle':'https://shuffle.com/?r=selfmade','Shuffle.us':'https://shuffle.us/?r=selfmade','Rainbet.com':'https://rainbet.com/?r=smkr','Rainbet (variant unspecified)':'https://rainbet.com/?r=smkr','Rainbet.us':'https://rainbet.us/?r=selfmade','MyPrize':'https://myprize.us/invite/Traystrees50','Thrill':'https://thrill.com/?r=selfmade','Goated':'https://goated.com/?r=selfmade','Winna':'https://winna.com/?bonus-center=true&SELFMADE','Qzino':'https://qzino.ai/?r=SELFMADE','Degen':'https://degen.com/r/selfmade','CrownCoins Casino':'https://crowncoinscasino.com/?utm_campaign=856db775-8290-42d7-93b4-76ddc67ddf4b&utm_source=friends','LoneStar':'https://www.lonestarcasino.com/refer/869128','Modo':'https://modo.us/?referralCode=Z901K9','Chanced':'https://chanced.com/c/v5a5yh','RealPrize':'https://www.realprize.com/refer/212990','AceBet':'https://acebet.cc/welcome/r/selfmade'}
LABEL={'verified':('✓ Valid','valid'),'unverified':('⚠ Check','check'),'expired':('✕ Expired','expired')}
counts=collections.Counter(r['status'] for r in rows)
def classify(r):
    if r.get('casino')!='Rainbet': return r['casino']
    t=(r.get('notes','')+' '+r.get('url','')).lower()
    if 'rainbet.us' in t or 'sweeps' in t or ' sc' in t: return 'Rainbet.us'
    if 'rainbet.com' in t or '$' in t: return 'Rainbet.com'
    return 'Rainbet (variant unspecified)'
groups=collections.defaultdict(list)
for r in sorted(rows,key=lambda x:x.get('seen',''),reverse=True): groups[classify(r)].append(r)
def esc(x): return html.escape(str(x or ''),quote=True)
cards=[]
for casino in sorted(groups,key=lambda c:-len(groups[c])):
    items=[]
    for r in groups[casino]:
        lab,cls=LABEL.get(r['status'],('⚠ Check','check'))
        code=f'<code>{esc(r["code"])}</code>' if r.get('code') else ''
        link=f'<a class="claim" href="{esc(r["url"])}" target="_blank" rel="noopener noreferrer">Claim / Open</a>' if r.get('url') else ''
        items.append(f'<article class="card {cls}"><div class="meta"><span class="badge {cls}">{lab}</span><time>{esc(r.get("seen"))}</time></div>{code}<p>{esc(r.get("notes"))}</p>{link}</article>')
    signup=f'<a class="signup" href="{esc(SIGNUP[casino])}" target="_blank" rel="noopener noreferrer">Sign up first → then claim</a>' if casino in SIGNUP else ''
    cards.append(f'<section id="{esc(casino.lower().replace(" ","-"))}"><h2>{esc(casino)} <span>{len(groups[casino])}</span></h2>{signup}<div class="grid">{"".join(items)}</div></section>')
updated=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Smokerz Freebies — Existing-User Drops | Smokerz Sektion</title><meta name="description" content="Auto-updating existing-user freebies and bonus codes, grouped by platform. Sign up first, then claim. 18+.">
<style>:root{{--bg:#070b08;--panel:#111812;--line:#27402f;--text:#f2f7f0;--muted:#9aab9e;--green:#35e065;--gold:#e8c15a}}*{{box-sizing:border-box}}body{{margin:0;background:radial-gradient(60rem 28rem at 50% -8rem,rgba(53,224,101,.16),transparent),var(--bg);color:var(--text);font-family:system-ui,sans-serif}}.wrap{{width:min(1100px,calc(100% - 32px));margin:auto;padding:28px 0 60px}}h1{{font-size:clamp(2rem,6vw,4rem);margin:.2em 0}}h1 span,.goat{{color:var(--green)}}.sub{{color:var(--muted)}}.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}}.stats div{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 16px}}.stats b{{font-size:1.4rem;color:var(--green)}}input{{width:100%;padding:14px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--text);font-size:1rem}}section{{margin-top:34px}}h2 span{{color:var(--muted);font-size:.9rem}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px;margin-top:12px}}.card{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px}}.card.expired{{opacity:.55}}.meta{{display:flex;justify-content:space-between;color:var(--muted);font-size:.85rem}}.badge.valid{{color:var(--green)}}.badge.check{{color:var(--gold)}}.badge.expired{{color:#ff8a8a}}code{{display:block;font-size:1.05rem;color:var(--gold);margin:10px 0;word-break:break-all}}p{{color:var(--muted);font-size:.92rem}}a.claim,a.signup{{display:inline-block;background:var(--green);color:#04140a;font-weight:800;padding:9px 14px;border-radius:10px;text-decoration:none}}a.signup{{background:transparent;color:var(--green);border:1px solid var(--green)}}footer{{color:var(--muted);margin-top:40px}}</style></head>
<body><main class="wrap"><div class="goat">🐐 SMOKERZ SEKTION · TRAYSTREES50</div><h1>Smokerz <span>Freebies</span></h1>
<p class="sub">Existing-user freebies &amp; bonus codes, auto-updated. <b>Sign up first, then click n claim.</b> Codes can expire or be wager-gated — check terms on site. 18+ · Play responsibly.</p>
<p class="sub">Hub: <a href="https://traystrees50.github.io/smokerz-hub/">smokerz-hub</a> · Discord: <a href="https://discord.gg/UQNa3x7ZUM">discord.gg/UQNa3x7ZUM</a> · Kick: <a href="https://kick.com/traystrees50">kick.com/traystrees50</a></p>
<div class="stats"><div><b>{len(rows)}</b><br>published</div><div><b>{counts['verified']}</b><br>✓ Valid</div><div><b>{counts['unverified']}</b><br>⚠ Check</div><div><b>{counts['expired']}</b><br>✕ Expired</div><div><b>{len(groups)}</b><br>platforms</div></div>
<p class="sub">Updated {updated}</p><input id="q" type="search" placeholder="Search platform or code…" oninput="document.querySelectorAll('.card').forEach(c=>c.style.display=c.textContent.toLowerCase().includes(this.value.toLowerCase())?'':'none')">
{''.join(cards)}<p class="sub">Rainbet.us: no .us codes currently tracked — sign up: <a href="https://rainbet.us/?r=selfmade">rainbet.us/?r=selfmade</a> · Rainbet.com sign up: <a href="https://rainbet.com/?r=smkr">rainbet.com/?r=smkr</a></p><footer>Removed brands excluded. Referral links are Traystrees50 / SELFMADE only. No auto-claiming — every claim is manual on the platform site.</footer></main></body></html>'''
(ROOT/'index.html').write_text(page)
print(f"built {len(rows)} valid={counts['verified']} check={counts['unverified']} expired={counts['expired']} platforms={len(groups)}")
