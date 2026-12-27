# store pages of the most popular games: all player tags with votes + description text (for "a game with horses" kind of prompts)
import urllib.request,json,re,sys,os,gzip,time,html
from concurrent.futures import ThreadPoolExecutor
ids=[int(x) for x in open(sys.argv[1]).read().split()];O='/tmp/build/pages/';os.makedirs(O,exist_ok=True)
def get(a):
    f=O+f'{a}.json'
    if os.path.exists(f): return 0
    for k in range(6):
        try:
            r=urllib.request.Request(f'https://store.steampowered.com/app/{a}/?l=english&cc=us',headers={'User-Agent':'Mozilla/5.0','Accept-Encoding':'gzip','Cookie':'birthtime=0; mature_content=1; wants_mature_content=1; lastagecheckage=1-0-1990; Steam_Language=english'})
            u=urllib.request.urlopen(r,timeout=40);b=u.read();b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b;t=b.decode('utf8','replace')
            m=re.search(r'InitAppTagModal\(\s*\d+,\s*(\[.*?\]),\n',t,re.S)
            nm=re.search(r'id="appHubAppName"[^>]*>(.*?)</div>',t,re.S)
            if not nm: json.dump({'a':a,'none':u.geturl()},open(f,'w'));return 1
            strip=lambda s:html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',s)))
            sh=re.search(r'class="game_description_snippet">(.*?)</div>',t,re.S)
            ab=re.search(r'id="game_area_description"[^>]*>(.*?)(?:<div class="game_page_autocollapse|<!-- |id="game_area_content_desc)',t,re.S)
            rv=re.search(r'name="reviewCount" content="(\d+)"',t) or re.search(r'itemprop="reviewCount" content="(\d+)"',t)
            tot=re.search(r'for="review_type_all">All[^<]*<span class="user_reviews_count">\(([\d,]+)\)',t);pos=re.search(r'for="review_type_positive">[^<]*<span class="user_reviews_count">\(([\d,]+)\)',t)
            dt=re.search(r'<div class="date">(.*?)</div>',t)
            cats=sorted(set(map(int,re.findall(r'category2=(\d+)',t))))
            json.dump({'a':a,'name':strip(nm.group(1)).strip(),'tags':[(x['name'],x['count']) for x in json.loads(m.group(1))] if m else [],'short':strip(sh.group(1)) if sh else '','about':strip(ab.group(1))[:6000] if ab else '','rev':rv and int(rv.group(1)),'tot':tot and tot.group(1),'pos':pos and pos.group(1),'date':dt and dt.group(1),'cats':cats,'free':'Free to Play' in t and 'game_area_purchase_game' in t and bool(re.search(r'>\s*(Free to Play|Free To Play|Free)\s*<',t)),'buy':'game_area_purchase_game' in t},open(f,'w'));return 1
        except Exception as e:
            print(a,'retry',str(e)[:60],flush=True);time.sleep(5*(k+1)**2)
    return -1
t0=time.time()
with ThreadPoolExecutor(int(sys.argv[2])) as ex:
    for n,_ in enumerate(ex.map(get,ids)):
        if n%200==0: print(n,round(time.time()-t0),flush=True)
print('ALL DONE',flush=True)
