import json,os,urllib.request,time,sys
O='spyd.json';D=json.load(open(O)) if os.path.exists(O) else {}
nm=json.load(open('lists/miss.json'))
first=set(open('spyfirst.txt').read().split())
ids=[a for a in open('ids3.txt').read().split() if os.path.exists(f'pages/{a}.json') and 'none' in json.load(open(f'pages/{a}.json')) and a not in D]
ids.sort(key=lambda a:(a not in first,int(a)));print(len(ids),flush=True)
for n,a in enumerate(ids):
    for k in range(4):
        try:
            r=urllib.request.Request('https://steamspy.com/api.php?request=appdetails&appid='+a,headers={'User-Agent':'Mozilla/5.0'})
            d=json.load(urllib.request.urlopen(r,timeout=30));D[a]={k:d.get(k) for k in('name','positive','negative','tags','price','initialprice','owners','ccu','genre')};break
        except Exception as e: print(a,str(e)[:60],flush=True);time.sleep(10*(k+1))
    time.sleep(.6)
    if n%50==49: json.dump(D,open(O,'w'));print(n,flush=True)
json.dump(D,open(O,'w'));print('ALL DONE')
