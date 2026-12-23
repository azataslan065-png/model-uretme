import re,base64,collections,os
d=collections.defaultdict(dict)
for l in open('/tmp/ci.log',errors='ignore'):
    m=re.search(r'LAB (\S+) (\d+) (\S+)',l)
    if m:d[m[1]][int(m[2])]=m[3]
os.makedirs('/tmp/lab',exist_ok=True)
for k,v in d.items():
    b=base64.b64decode(''.join(v[i] for i in range(len(v))));open('/tmp/lab/'+k,'wb').write(b);print(k,len(b))
