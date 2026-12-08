import json,glob,sys,os
d=json.load(open('sorted.json'))
terms=[x[0] for v in d['alpha'].values() for x in v]+[x[0] for v in d['kana'].values() for x in v]
body={}
for f in sorted(glob.glob('body/body_*.txt')):
    for n,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if not l or l.startswith('#'): continue
        p=l.split('|')
        if len(p)!=6: print('FIELDS',f,n,len(p),p[0]); continue
        if p[0] in body: print('DUP',p[0])
        body[p[0]]=p
missing=[t for t in terms if t not in body]; extra=[t for t in body if t not in terms]
print('terms',len(terms),'body',len(body),'missing',missing,'extra',extra)
bad=[]
for t,p in body.items():
    for r in [x.strip() for x in p[4].split('、') if x.strip()]:
        if r not in body: bad.append((t,r))
        if r==t: bad.append((t,'self'))
print('bad refs',bad)
L=[len(p[3]) for p in body.values()]; O=[len(p[2]) for p in body.values()]
print('detail len max',max(L),'avg',sum(L)//len(L),'one max',max(O))
print('longest',sorted(body.values(),key=lambda p:-len(p[3]))[0][0])
# ルール（2026-11-26）: 説明文（ひとことで＋くわしく）は150文字以内
LIMIT=100
over=[(t,len(p[2])+len(p[3])) for t,p in body.items() if len(p[2])+len(p[3])>LIMIT]
print('over100',over)
if over: sys.exit(1)
# ルール（2026-11-26）: すべての語に「使う場面」を1文（usage_*.txt）
USE={}
for f in sorted(glob.glob('body/usage_*.txt')):
    for l in open(f):
        if l.strip() and not l.startswith('#'): k,v=l.rstrip('\n').split('|',1); USE[k]=v
nouse=[t for t in body if t not in USE]
print('no usage',nouse)
if nouse: sys.exit(1)
# 本文の英訳（body/en/en_*.txt）が全語にあるか
ENB={}
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'en','en_*.txt'))):
    for line in open(f,encoding='utf-8'):
        if '|' in line and not line.startswith('#'):
            k,v=line.rstrip('\n').split('|',1); ENB[k]=v
noen=[t for t in body if t not in ENB]
print('no english',noen)
if noen: sys.exit(1)
