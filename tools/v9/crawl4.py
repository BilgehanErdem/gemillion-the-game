# Whole Steam library (name, tags, reviews, review %, release, price), "feel" tags, and well-known publishers.
import json,urllib.request,urllib.parse,time,re,os,html,threading,queue
OUT='/tmp/build/steam4/'
EN={t['name'].strip():t['tagid'] for t in json.load(open('/tmp/build/tags/english.json'))}
FEEL="Co-op|Online Co-Op|Local Co-Op|PvP|Split Screen|Funny|Cute|Pixel Graphics|Story Rich|Difficult|Relaxing|Cozy|Comedy|Mystery|Female Protagonist|Choices Matter|Multiple Endings|Hand-drawn|Physics|Destruction|Cartoony|Memes|Snow|Supernatural|Local Multiplayer|Fast-Paced|Character Customization|Family Friendly|Competitive|Massively Multiplayer|eSports|Loot|Retro|1980s|1990's|Isometric|Side Scroller|Top-Down|Arcade|Level Editor|Moddable|Remake|Sequel|Dark Humor|Parody|Villain Protagonist|Cleaning|Decorating|Typing|Surreal|Psychedelic|Based On A Novel|Underground|Team-Based|Perma Death|Education|Immersive Sim|Thriller|Futuristic|Modern|Procedural Generation|Emotional|Minimalist|Jump Scare|Great Soundtrack|Collectathon|Bullet Time|Time Attack|Classic|Old School|Romance|Exploration|Programming|Asymmetric VR|Minigames|Turn-Based|Text-Based|Wholesome|Dating Sim|Comic Book|Software".split('|')
PUB=["Valve","Ubisoft","Electronic Arts","Bethesda Softworks","CAPCOM Co., Ltd.","SEGA","Square Enix","Bandai Namco Entertainment Inc.","Devolver Digital","Paradox Interactive","2K","Rockstar Games","Team17","THQ Nordic","Xbox Game Studios","PlayStation Publishing LLC","Warner Bros. Games","Focus Entertainment","Activision","KONAMI","tinyBuild","Annapurna Interactive","Raw Fury","Coffee Stain Publishing","Curve Games","Deep Silver","KOEI TECMO GAMES CO., LTD.","505 Games","Humble Games","Daedalic Entertainment","Big Fish Games","Kalypso Media","NACON","Microids","Chucklefish","Playdigious","PlayWay S.A.","Hooded Horse","Kwalee","Disney","LucasArts","Atari","Wadjet Eye Games","Telltale","Klei Entertainment","11 bit studios","Gearbox Publishing","Bohemia Interactive","Croteam","Frontier Developments","Private Division","Artifex Mundi","NIS America, Inc.","Spike Chunsoft Co., Ltd.","Dotemu","Good Shepherd Entertainment","Fellow Traveller","New Blood Interactive","Finji","Headup"]
REV=re.compile(r'(\d+)% of the ([\d,]+) user reviews')
def parse(h):
    out=[]
    for ch in h.split('<a href=')[1:]:
        m=re.search(r'data-ds-appid="(\d+)"',ch);t=re.search(r'<span class="title">(.*?)</span>',ch)
        if not m or not t: continue
        tg=re.search(r'data-ds-tagids="\[([\d,]*)\]"',ch);rl=re.search(r'search_released[^>]*>\s*(.*?)\s*</div>',ch,re.S);pr=re.search(r'data-price-final="(\d+)"',ch);r=REV.search(ch)
        op=re.search(r'discount_original_price">([^<]*)<',ch)
        out.append([int(m.group(1)),html.unescape(t.group(1)),[int(x) for x in tg.group(1).split(',') if x] if tg else [],int(r.group(2).replace(',','')) if r else 0,rl.group(1) if rl else '',int(pr.group(1)) if pr else -1,int(r.group(1)) if r else -1,op.group(1) if op else ''])
    return out
def get(url):
    for tr in range(8):
        try: return json.loads(urllib.request.urlopen(url,timeout=40).read())
        except Exception as e: print('retry',e,flush=True);time.sleep(12*(tr+1))
B='https://store.steampowered.com/search/results/?category1=998&infinite=1&count=100&cc=us&l=english&'
q=queue.Queue()
for p in PUB: q.put(('pub_'+re.sub(r'\W+','_',p),'publisher='+urllib.parse.quote(p)))
for k in range(28): q.put(('ALL_%02d'%k,'sort_by=Released_DESC'))
for t in FEEL:
    if t in EN: q.put(('tag_%d'%EN[t],'tags=%d'%EN[t]))
    else: print('no tag',t)
def work():
    while True:
        try: k,qs=q.get_nowait()
        except queue.Empty: return
        fn=OUT+k+'.json'
        if os.path.exists(fn): continue
        rows=[];s=0;tot=0;end=10**9
        if k.startswith('ALL_'): s=int(k[4:])*5000;end=s+5000
        while True:
            t0=time.time();d=get(B+qs+'&start=%d'%s)
            if not d: print('FAIL',k,s,flush=True);break
            P=parse(d['results_html']);tot=d['total_count'];rows+=P;s+=100
            if s%5000==0: print(k,s,tot,flush=True)
            if s>=tot or s>=end or (not P and s>tot-300): break
            time.sleep(max(0,0.6-(time.time()-t0)))
        json.dump(rows,open(fn,'w'));print('DONE',k,len(rows),tot,flush=True)
T=[threading.Thread(target=work) for _ in range(5)]
[x.start() for x in T];[x.join() for x in T];print('ALL DONE',flush=True)
