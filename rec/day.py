# day.py DAY render|fast [game]: one whole day, from getting up to going to bed. Reads saves/dNN.json, leaves saves/d(NN+1).json
import sys, os, json, time; sys.path.insert(0,'.'); from bot import *
R='./'; D=int(sys.argv[1]); render=sys.argv[2]=='render'; SV=R+('saves/' if not render else 'rsaves/'); os.makedirs(SV,exist_ok=True)
src=R+'saves/d%02d.json'%D; sv=json.load(open(src)) if D>1 else None; t0=time.time()
with sync_playwright() as p:
    g=Eng(p,render,R+'vid/d%02d.mp4'%D,save=sv['save'] if sv else None,seed=7000+D); log=open(R+('log/r%02d.txt' if render else 'log/d%02d.txt')%D,'w'); b=Bot(g,D,log)
    b.ax,b.az=60,0
    if D>1: g.ev("()=>{ document.getElementById('bStart').click() }")
    while not b.end and g.t<3.6e6: b.step()
    if b.end=='next':
        g.press('#bNext',400) if not (D==50) else g.press('#bNext',400)
        if D<50: s2=g.ev("()=>localStorage.getItem('gsp-save2')"); json.dump({'save':s2,'t':g.t},open(SV+'d%02d.json'%(D+1),'w'))
        else: b.end=None; 
    while D==50 and b.end!='fin' and b.end!='stuck' and g.t<3.6e6: b.step()
    e=g.ev("()=>__errs.slice(0,4)"); v=g.ev("()=>[S.chapter,S.night,S.money,Math.round(S.fear),S.stat]"); msg='day %d %s %s play %.1f min real %.0f s frames %d fell back %d talked %d %s errs %s'%(D,'render' if render else 'fast',b.end,g.t/60000,time.time()-t0,g.nf,b.fall,b.talked,b.note,(e+g.errs)[:3]); print(msg,v,flush=True); log.write(msg+'\n'); g.close()
