#!/bin/bash
# brings back every night that is finished on GitHub, and says how each one ended
cd /home/claude/work/gh; mkdir -p got; for r in $(git ls-remote --heads origin 'rec-[0-9]*' | sed 's#.*refs/heads/##'); do N=${r#rec-}; [ -f got/d$N.mp4 ] && continue; git fetch -q origin "+refs/heads/$r:refs/remotes/origin/$r" && git archive origin/$r | tar x -C got; done
python3 - <<'P'
import json,glob,os,re
G='/home/claude/work/gh/got/'; S='/home/claude/work/play4/saves/'; F='/home/claude/work/play3/saves/'
for f in sorted(glob.glob(G+'d*.mp4')):
    n=int(f[-6:-4]); a=G+'d%02d.json'%(n+1); b=S+'d%02d.json'%(n+1); m='?'
    if os.path.exists(a) and os.path.exists(b):
        x,y=[json.loads(json.load(open(q))['save']) for q in (a,b)]; m='same' if x['money']==y['money'] else 'money %s, next night starts with %s'%(x['money'],y['money'])
    L=G+'r%02d.txt'%n; t=open(L).read().strip().split('\n')[-1] if os.path.exists(L) else ''; print(n,round(os.path.getsize(f)/1048576,1),'MB',m,'|',re.sub(r'\[.*?errs','errs',t)[:110])
P
