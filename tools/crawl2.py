import json,urllib.request,time,re,os,html,sys,threading,queue
sys.path.insert(0,'/tmp/build')
EXC=set(x.strip() for x in """Indie|Action|Adventure|Casual|Singleplayer|Simulation|Strategy|2D|3D|Early Access|Atmospheric|Free to Play|Colorful|Story Rich|Exploration|Multiplayer|Cute|Pixel Graphics|First-Person|Combat|Stylized|Funny|Controller|PvE|Third Person|Realistic|Linear|Replay Value|Great Soundtrack|Tutorial|Beautiful|Addictive|Epic|Classic|Cult|Sequel|Remake|Reboot|Short|Soundtrack|Mod|Moddable|Gaming|Hardware|Benchmark|Touch-Friendly|Mouse Only|Voice Control|TrackIR|360 Video|Asymmetric VR|Desktop Companion|Software|Utilities|Design & Illustration|Animation & Modeling|Game Development|Video Production|Audio Production|Photo Editing|Software Training|Education|Instrumental Music|Rock Music|Electronic Music|8-bit Music|Nostalgia|Experimental|Immersive|Emotional|Sexual Content|Nudity|Hentai|Gore|Violent|Dating Sim|Otome|Gambling|Romance|Dark|Psychological|Surreal|Abstract|Episodic|Silent Protagonist|Intentionally Awkward Controls|Music-Based Procedural Generation|Faith|Memes|Conspiracy|Philosophical|Dynamic Narration|Lore-Rich|Dialogue Heavy|Cinematic|Narrative|Nonlinear|Real-Time|Turn-Based|Character Customization|Multiple Endings|Choices Matter|Quick-Time Events|Language Learning|Typing|Spelling|Programming|Based On A Novel|Old School|Minimalist|Difficult|Fast-Paced|Hand-drawn|Cartoon|Cartoony|Family Friendly|Relaxing|Wholesome|Cozy|Competitive|Team-Based|Class-Based|Perma Death|Time Attack|Score Attack|Touch-Friendly|Split Screen|4 Player Local|Asynchronous Multiplayer|Local Multiplayer|Grid-Based Movement|Hex Grid|Procedural Generation|Physics|Destruction|Level Editor|Inventory Management|Loot|Collectathon|Minigames|Organizing|Cleaning|Decorating|Comedy|Dark Humor|Dark Comedy|Satire|Parody|Psychedelic|Supernatural|Thriller|Mystery|Modern|Futuristic|Retro|1980s|1990's|Female Protagonist|Villain Protagonist|Jump Scare|Bullet Time|2.5D|Isometric|Top-Down|Side Scroller|Arcade|Party|Gun Customization|Underground|Snow|Real-Time with Pause|Co-op|Online Co-Op|Co-op Campaign|Local Co-Op|PvP|Massively Multiplayer|eSports|Immersive Sim""".split('|'))
tags=[t for t in json.load(open('/tmp/build/tags/english.json')) if t['name'].strip() not in EXC]
print(len(tags),'tags',flush=True)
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
    for tr in range(6):
        try: return json.loads(urllib.request.urlopen(url,timeout=40).read())
        except Exception as e: print('retry',e,flush=True);time.sleep(15*(tr+1))
q=queue.Queue()
for t in tags: q.put(t)
def work():
    while True:
        try: t=q.get_nowait()
        except queue.Empty: return
        out=f"/tmp/build/steam2/{t['tagid']}.json"
        if os.path.exists(out): continue
        rows=[];start=0;quiet=0;total=0
        while True:
            t0=time.time()
            d=get(f"https://store.steampowered.com/search/results/?tags={t['tagid']}&category1=998&infinite=1&start={start}&count=100&cc=us&l=english")
            if not d: break
            P=parse(d['results_html']);total=d['total_count'];rows+=P
            quiet=quiet+1 if sum(x[3]>=20 for x in P)<5 else 0
            start+=100
            if not P or start>=total or quiet>=6 or start>=25000: break
            time.sleep(max(0,1.2-(time.time()-t0)))
        json.dump(rows,open(out,'w'));print(t['name'],len(rows),'pages',start//100,'total',total,flush=True)
ths=[threading.Thread(target=work) for _ in range(3)]
[x.start() for x in ths];[x.join() for x in ths];print('ALL DONE',flush=True)
