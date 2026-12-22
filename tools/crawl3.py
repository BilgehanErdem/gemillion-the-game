# Finish every tag crawl to the end (crawl2 stopped early on quiet pages), keeping all rows.
import json,os,glob,time,threading,queue,sys
sys.argv=['x'];src=open('/tmp/build/crawl2.py').read()
exec(src.split('q=queue.Queue()')[0].split("tags=[t for t")[0])  # EXC, parse, REV, get
exec("def parse"+src.split("def parse")[1].split("q=queue.Queue()")[0])
q=queue.Queue()
for f in sorted(glob.glob('/tmp/build/steam2/*.json'),key=os.path.getsize): q.put(int(os.path.basename(f)[:-5]))
q.put(113)
def work():
    while True:
        try: tid=q.get_nowait()
        except queue.Empty: return
        fn=f'/tmp/build/steam2/{tid}.json';done=f'/tmp/build/steam3/{tid}.done'
        if os.path.exists(done): continue
        rows=json.load(open(fn)) if os.path.exists(fn) else []
        seen={r[0] for r in rows};start=(len(rows)//100)*100;total=None;add=0
        while total is None or start<total:
            t0=time.time()
            d=get(f"https://store.steampowered.com/search/results/?tags={tid}&category1=998&infinite=1&start={start}&count=100&cc=us&l=english")
            if not d: break
            total=d['total_count'];P=parse(d['results_html'])
            if not P: break
            for r in P:
                if r[0] not in seen: seen.add(r[0]);rows.append(r);add+=1
            start+=100
            time.sleep(max(0,1.2-(time.time()-t0)))
        json.dump(rows,open(fn,'w'));open(done,'w').write(str(add));print(tid,'added',add,'rows',len(rows),'total',total,flush=True)
os.makedirs('/tmp/build/steam3',exist_ok=True)
ths=[threading.Thread(target=work) for _ in range(3)]
[x.start() for x in ths];[x.join() for x in ths];print('ALL DONE',flush=True)
