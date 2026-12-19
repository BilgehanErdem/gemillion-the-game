import json,urllib.request,time,re,os,html,sys
T={'Metroidvania': 1628,'Open World': 1695, 'Souls-like': 29482, 'Horror': 1667, 'Survival': 1662, 'Puzzle': 1664, 'Racing': 699, 'City Builder': 4328, 'Sandbox': 3810, 'Space': 1755, 'Farming Sim': 87918, 'Card Game': 1666, 'FPS': 1663, 'Zombies': 1659, 'Roguelike': 1716, 'Roguelite': 3959, 'Platformer': 1625, 'Stealth': 1687, 'Cyberpunk': 4115, 'Post-apocalyptic': 3835, 'Turn-Based Strategy': 1741, 'Medieval': 4172, 'Pirates': 1681, 'Dinosaurs': 5160, 'Free':113}
def parse(h):
    out=[]
    for ch in h.split('<a href=')[1:]:
        m=re.search(r'data-ds-appid="(\d+)"',ch);t=re.search(r'<span class="title">(.*?)</span>',ch)
        if not m or not t: continue
        tg=re.search(r'data-ds-tagids="\[([\d,]*)\]"',ch);rl=re.search(r'search_released[^>]*>\s*(.*?)\s*</div>',ch,re.S);pr=re.search(r'data-price-final="(\d+)"',ch);r=REV.search(ch)
        out.append([int(m.group(1)),html.unescape(t.group(1)),[int(x) for x in tg.group(1).split(',') if x] if tg else [],int(r.group(1).replace(',','')) if r else 0,rl.group(1) if rl else '',int(pr.group(1)) if pr else -1])
    return out
REV=re.compile(r'of the ([\d,]+) user reviews')
def get(url):
    for tr in range(5):
        try: return json.loads(urllib.request.urlopen(url,timeout=40).read())
        except Exception as e: print('retry',e,flush=True);time.sleep(10*(tr+1))
for name,tid in T.items():
    out=f'/tmp/build/steam/{name.replace(" ","_")}.json'
    if os.path.exists(out): continue
    rows=[];start=0;quiet=0
    while True:
        t0=time.time()
        d=get(f"https://store.steampowered.com/search/results/?tags={tid}&category1=998&infinite=1&start={start}&count=100&cc=us&l=english")
        if not d: break
        h=d['results_html'];n=0;good=0
        P=parse(h);n=len(P);good=sum(x[3]>=20 for x in P);rows+=P
        quiet=quiet+1 if good<5 else 0
        start+=100
        if n==0 or start>=d['total_count'] or quiet>=6: break
        time.sleep(max(0,1.1-(time.time()-t0)))
    json.dump(rows,open(out,'w'));print(name,len(rows),'pages',start//100,flush=True)
print('ALL DONE',flush=True)
