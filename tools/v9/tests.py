# all known answers -> [theme, typed text]; written for refuse.cjs
import sys,json;sys.path.insert(0,'/tmp/build/v9');import kno
d=json.load(open('/tmp/build/g9.json'));use={x for p in d['p'] for x in p.split(' + ')}
L=[x for x in kno.load() if x[0] in use]
json.dump(L,open('/tmp/build/known.json','w'));print(len(L))
