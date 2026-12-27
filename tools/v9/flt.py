for l in open('/tmp/build/dbg.txt'):
    r=l.rstrip().split(': ',1)[-1]
    if '/1 |' in r+' |': print(l.strip()[:130])
