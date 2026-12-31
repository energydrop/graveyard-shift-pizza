# bot: plays the way a person would, with a mouse and a keyboard, at a person's pace
import json, math, random, time
from engine import *
ST="""()=>{ const on=id=>{ const e=document.getElementById(id); return !!e&&e.classList.contains('on') }, D=R3.dbg, h=D.HM, q=x=>document.querySelector(x), J=D.jess.position; return {ph:S.phase,ov:([...document.querySelectorAll('.ov.on')].map(e=>e.id).pop())||'',tc:TimeClock.on,cut:!!S.cutOn,idx:S.idx,n:S.queue?S.queue.length:0,talk:on('talk'),rp:document.querySelectorAll('#talk .rp').length,ans:on('ans'),ring:on('ring')||!!S.ring,ask:document.body.classList.contains('asking'),crp:[...document.querySelectorAll('#callR .rp')].map(b=>b.textContent),film:document.body.classList.contains('film'),ft:(q('#filmT')||{}).textContent||'',k:!!S.inK,ci:D.CL.on?R3.closeInfo():null,clean:Clean.on,busy:D.busy(),jp:D.jbusy(),t:h.t&&h.on?[h.t.x,h.t.z,h.t.ask||0]:null,cm:R3.canMove(),mode:D.mode,x:J.x,z:J.z,bub:(q('#bubble')||{}).textContent||'',paused:!!S.paused,lord:on('lord'),lr:[...document.querySelectorAll('#lordR .rp')].map(b=>[b.textContent,b.disabled]),fear:S.fear,money:S.money,ch:S.chapter,nt:S.night,clk:(q('#hClock')||{}).textContent,pt:on('ovPro')?(q('#proT')||{}).textContent.length:0,bl:!!S.blackout,eve:!!h.eve,hon:!!h.on} }"""
COOK="""()=>{ const K=R3.dbg.cook, C=K.C; if(S.phase!=='cook'||!S.inK) return {a:'gone'}; if(S.blackout||S.paused||C.lock||C.fin||C.gr) return {a:'wait'}; const c=S.cust, R=c.reqs||[c.req], P=S.pies||[], p=P.find(p=>p.loc==='table'), b=P.find(p=>p.loc==='board'); if(P.some(q=>q.loc==='move')) return {a:'wait'};
 const cov=a=>a.filter(v=>v>=.35).length/a.length;
 if(p&&!p.bakes){ const r=R[P.indexOf(p)]||R[0]; if(C.st!=='prep') return {a:'go',s:'prep'}; if(r.sauce&&cov(p.sA)<.62) return {a:'swirl',t:'sauce',v:cov(p.sA)}; if(r.cheese&&cov(p.cA)<.62) return {a:'swirl',t:'cheese',v:cov(p.cA)}; for(const t of r.tops){ const n=p.tops.filter(q=>q.t===t).length; if(n<12) return {a:'top',t:t,n:n} } if(r.bake===0) return {a:'raw'}; const i=K.oven.findIndex(d=>!d.p); if(i>=0) return {a:'oven',i:i} }
 for(const i of [0,1]){ const d=K.oven[i]; if(d.p&&!d.p.baking&&d.p.loc!=='move'){ const r=R[P.indexOf(d.p)]||R[0]; if(d.p.bakes<r.bake) return {a:'more',i:i}; if(!b) return {a:'out',i:i} } }
 if(b){ const r=R[P.indexOf(b)]||R[0]; if(C.st!=='cut') return {a:'go',s:'cut'}; if(C.auto) return {a:'wait'}; if(r.cut!=null&&b.cuts<r.cut) return {a:'cut',w:r.cut,n:b.cuts}; return {a:'box'} }
 const D=c.drinks||[]; if((S.cups||[]).length<D.length){ const w=C.work, d=D[S.cups.length]; if(C.st!=='soda') return {a:'go',s:'soda'}; return {a:'drink',s:d.s,k:d.k,w:w?{at:w.at,lid:!!w.lid,fill:w.fill}:null,pour:C.pour} } if(P.some(q=>q.baking)) return {a:'bake'}; return {a:'none'} }"""
CP="([x,y])=>{ const o=Clean.map(), C=R3.dbg.CLN.C; let a,b; if(C.type==='table'){ a=C.x+(x-o.tb.x)/o.tb.rx*.585; b=C.z+(y-o.tb.y)/o.tb.ry*.585 } else { a=C.x+(x-380)*.0025; b=C.z+(y-235)*.0025 } return R3.dbg.P(a,C.y,b) }"
def behind(ax,az,bx,bz):
    for r in ((3.3,5.1,-1.42,-.2),(7.35,9.6,-1.85,-.42)):
        t0,t1=0,1; dx,dz=bx-ax,bz-az; ok=True
        for p,q in ((-dx,ax-r[0]),(dx,r[1]-ax),(-dz,az-r[2]),(dz,r[3]-az)):
            if abs(p)<1e-6:
                if q<0: ok=False; break
            else:
                u=q/p
                if p<0:
                    if u>t1: ok=False; break
                    t0=max(t0,u)
                else:
                    if u<t0: ok=False; break
                    t1=min(t1,u)
        if ok and t0<t1: return True
    return False
DOORS=[['2B',-4.9,.82],['1B',-2.6,.84],['1C',1.2,.82],['1A',-6.15,.84]]
class Bot:
    def __init__(s,g,day,log): s.g=g; s.day=day; s.log=log; s.did=set(); s.dstat={}; s.fall=0; s.note=[]; s.end=None; s.trail=[]; s.talked=0; s.lastchg=0; s.lk=None; s.tk=None
    def say(s,*a): m='%7.1f  '%(s.g.t/1000)+' '.join(str(x) for x in a); s.log.write(m+'\n'); s.log.flush()
    def st(s): return s.g.ev(ST)
    def P(s,x,y,z): return s.g.ev("a=>R3.dbg.P(a[0],a[1],a[2])",[x,y,z])
    def read(s,n,lo=700,hi=9000,c=30): s.g.adv(max(lo,min(hi,n*c)))
    def inb(s,q): return q and 4<q[0]<s.g.W-4 and 4<q[1]<s.g.H-4
    def go(s,x,z,wait=0):
        s.g.ev("([x,z])=>R3.dbg.go(x,z)",[x,z]); t=0
        while t<wait:
            s.g.adv(200); t+=200
            if not s.g.ev("()=>R3.dbg.busy()"): break
    # ---- screens ----
    def overlay(s,o):
        g=s.g; T=lambda q:len(g.ev("q=>(document.querySelector(q)||{}).innerText||''",q))
        if o=='ovTitle':
            g.adv(5000); g.press('#bNew'); g.adv(400)
            if g.ev("()=>document.getElementById('ovTitle').classList.contains('on')"): g.press('#bNew')
        elif o=='ovWarn': s.read(T('#ovWarn'),2500,7000,18); g.press('#bWarn')
        elif o=='ovNote': s.read(T('#ovNote .card'),2500,11000,20); g.press('#bNoteOk')
        elif o=='ovBook': s.read(T('#ovBook .card'),2500,9000,16); g.press('#bBookOk')
        elif o=='ovRules': g.adv(5000); g.press('#bRulesOk')
        elif o=='ovNews': s.read(T('#ovNews .card'),3500,9000,26); g.press('#bNewsN')
        elif o=='ovInv': g.adv(3500); g.press('#bInvOk')
        elif o=='ovApt': s.say('CAUGHT by the man'); s.note.append('caught'); g.adv(4500); g.press('#bApt')
        elif o=='ovOver': s.say('TOO MANY MISTAKES'); s.note.append('over'); g.adv(4000); g.press('#bRetry')
        elif o=='ovLap':
            for i in range(9):
                g.adv(1700); b=g.box('#lpF'); g.move(b[0]+random.uniform(-40,40),b[1]+random.uniform(-20,20),200) if b else None; g.ms.wheel(0,150)
                if not g.ev("()=>document.getElementById('ovLap').classList.contains('on')"): return
            g.press('#bLap')
        elif o=='ovEnd':
            s.read(T('#ovEnd .card'),4500,11000,24); s.end='next'
        elif o=='ovFin': g.adv(9000); s.end='fin'
        elif o=='ovFaint': g.adv(500)
        elif o=='ovPro': g.adv(500)
        else: g.adv(400)
        g.adv(200)
    # ---- the kitchen, by hand ----
    def P3(s,x,y,z): return s.g.ev("a=>R3.dbg.cook.P3(a[0],a[1],a[2])",[x,y,z])
    def fresh(s): s.g.ev("()=>{ R3.dbg.cam.updateMatrixWorld(); R3.dbg.scn.updateMatrixWorld() }")
    def drag(s,a,b,ms=800,settle=650):
        g=s.g; q=s.P3(*a); g.move(q[0],q[1],240); s.fresh(); g.ms.down(); g.adv(150); q=[q[0]+10,q[1]-5]; g.ms.move(*q); g.adv(420); n=int(ms/50)
        for i in range(1,n+1): t=s.P3(*b); f=i/n; f=f*f*(3-2*f); x=q[0]+(t[0]-q[0])*f; y=q[1]+(t[1]-q[1])*f; x=max(2,min(g.W-2,x)); y=max(2,min(g.H-2,y)); g.ms.move(x,y); g.adv(50)
        g.adv(250); t=s.P3(*b); g.ms.move(max(2,min(g.W-2,t[0])),max(2,min(g.H-2,t[1]))); g.adv(80); g.ms.up(); g.mx,g.my=max(2,min(g.W-2,t[0])),max(2,min(g.H-2,t[1])); g.adv(settle)
    def tub(s,t):
        i={'sauce':0,'cheese':1,'pep':2,'mush':3,'olive':4,'pepper':5,'sausage':6,'onion':7,'pine':8,'bacon':9,'jalap':10,'anchovy':11}[t]; b=i>5; s.fresh(); q=s.P3(-.475+(i%6)*.19,.92+(.15 if b else .07),-.335 if b else -.125); s.g.click(q[0],q[1],320); s.g.adv(520)
        if s.g.ev("()=>S.tool")!=t: s.g.ev("t=>setTool(t)",t)
    def pie(s,r,a): return s.P3(math.cos(a)*r*.19,.945,.17+math.sin(a)*r*.19)
    def cook(s):
        g=s.g; c=g.ev(COOK); a=c['a']; (s.trail.append((round(g.t/1000,1),json.dumps(c))) if a not in('wait','bake') else 0); key=json.dumps([a,c.get('t'),c.get('i'),c.get('n') if a in('cut','top') else 0,round(c.get('v',0),1),c.get('w')]); s.dstat[key]=s.dstat.get(key,0)+1; tries=s.dstat[key]
        if key!=s.dstat.get('lk') and a not in('wait','bake'): s.dstat={'lk':key,key:1,'dl':0}; tries=1
        if a in('gone','wait','bake','none'): g.adv(300); return
        if tries>6: s.fall+=1; s.say('helping hand for',c); g.ev("""c=>{ const m={oven:'oven',raw:'raw',more:'more:'+c.i,out:'out:'+c.i,cut:'cut',box:'box',go:'go:'+c.s}; if(c.a==='swirl'||c.a==='top') autoAdd(c.t); else if(m[c.a]) R3.cookAct(m[c.a]); else if(c.a==='drink'){ const C=R3.dbg.cook.C,w=C.work; if(!w) R3.cookAct('cup:'+c.s); else if(w.lid) R3.cookAct('carrier'); else if(w.at==='hand') R3.cookAct('spot:'+c.k); else if(w.fill<.9){ if(C.pour<0) R3.cookPress(c.k) } else { R3.cookRelease(); R3.cookAct('lid') } } }""",c); g.adv(900); return
        if a=='go': g.press('#ck [data-a="go:%s"]'%c['s']) or g.ev("s=>R3.cookAct('go:'+s)",c['s']); g.adv(900)
        elif a=='swirl':
            if g.ev("()=>S.tool")!=c['t']: s.tub(c['t'])
            r0=.12 if c['v']<.3 else .55; q=s.pie(r0,0); g.move(q[0],q[1],260); g.ms.down(); n=70 if c['v']<.3 else 26; ph=random.uniform(0,6.28)
            for i in range(n):
                k=i/(n-1); an=ph+k*(3.3 if n>30 else 1.15)*6.283; r=r0+(.86-r0)*(k if n>30 else random.uniform(.2,1)); q=s.pie(r,an); g.ms.move(q[0],q[1]); g.adv(50); g.mx,g.my=q
                if i%8==7:
                    d=g.ev(COOK)
                    if d['a']!='swirl' or d['t']!=c['t']: break
            g.ms.up(); g.adv(200)
        elif a=='top':
            if g.ev("()=>S.tool")!=c['t']: s.tub(c['t'])
            for i in range(c['n'],12):
                an=i*2.4+sum(map(ord,c['t']))%6; r=.16+.6*math.sqrt((i+.5)/12); an,r=(an,r) if tries<2 else (random.uniform(0,6.28),random.uniform(.12,.62)); q=s.pie(r,an); g.move(q[0],q[1],110); g.ms.down(); g.adv(50); g.ms.up(); g.adv(120)
                if g.ev("t=>{ if(S.phase!=='cook'||S.blackout||!S.pizza) return 99; return S.pizza.tops.filter(q=>q.t===t).length }",c['t'])>=12: break
        elif a=='raw': g.ev("()=>R3.cookAct('raw')"); g.adv(900)
        elif a=='oven':
            if g.ev("()=>R3.dbg.cook.C.st")!='prep': g.ev("()=>R3.cookAct('go:prep')"); g.adv(900)
            s.drag((-.235,.94,.24),(1.62,1.42 if c['i']==0 else 1.05,.05),900,900)
        elif a=='more':
            if g.ev("()=>R3.dbg.cook.C.st")!='oven': g.ev("()=>R3.cookAct('go:oven')"); g.adv(900)
            s.fresh(); q=s.P3(1.2,[1.32,.97][c['i']],.08); g.click(q[0],q[1],300); g.adv(500)
            if g.ev(COOK)['a']=='more': g.ev("i=>R3.cookAct('more:'+i)",c['i']); g.adv(500)
        elif a=='out':
            if g.ev("()=>R3.dbg.cook.C.st")!='oven': g.ev("()=>R3.cookAct('go:oven')"); g.adv(1000)
            s.drag((1.62,1.37 if c['i']==0 else 1.02,-.2),(2.68,.96,.13),900,700)
        elif a=='cut': s.cutit(c)
        elif a=='box':
            if g.ev("()=>R3.dbg.cook.C.st")!='cut': g.ev("()=>R3.cookAct('go:cut')"); g.adv(900)
            nb=g.ev("()=>[S.boxes.length,(S.pies||[]).map(p=>p.loc).join()]"); s.drag((2.68,.96,.13),(3.27,.93,.13),700,600); s.lid()
        elif a=='drink': s.drink(c)
    def lid(s):
        g=s.g
        if not g.ev("()=>(S.pies||[]).some(p=>p.loc==='box')||!!(R3.dbg.cook.C.bx)"): pass
        s.fresh(); q=s.P3(3.27,1.32,-.1); g.move(q[0],q[1],220); g.ms.down(); g.adv(80)
        for i in range(8): g.ms.move(q[0],min(g.H-3,q[1]+i*g.H*.022)); g.adv(50)
        g.ms.up(); g.my=min(g.H-3,q[1]+7*g.H*.022); g.adv(1500)
    def cutit(s,c):
        g=s.g; n=c['w']//2; done=c['n']//2; g.adv(200); s.fresh(); A0=.62; q=s.P3(2.68+math.cos(A0)*.262+.02,.98,.13+math.sin(A0)*.262); g.move(q[0],q[1],260); s.fresh(); g.ms.down(); g.adv(120); ang=[A0+i*math.pi/n for i in range(n)]
        for j,a in enumerate(ang):
            r=.235; A=(2.68+math.cos(a)*r,.13+math.sin(a)*r); B=(2.68-math.cos(a)*r,.13-math.sin(a)*r)
            for i in range(13): f=i/12; q=s.P3(A[0]+(B[0]-A[0])*f,.955,A[1]+(B[1]-A[1])*f); g.ms.move(*q); g.mx,g.my=q; g.adv(50)
            if g.ev("()=>{ const b=(S.pies||[]).find(p=>p.loc==='board'); return !b||b.cuts }") in (True,) : break
            if j<n-1:
                a2=ang[j+1]; t0=a+math.pi; t1=a2 if abs(a2-t0)<math.pi else a2+2*math.pi
                for i in range(9): t=t0+(t1-t0)*i/8; q=s.P3(2.68+math.cos(t)*.24,.955,.13+math.sin(t)*.24); g.ms.move(*q); g.mx,g.my=q; g.adv(50)
        g.ms.up(); g.adv(350)
    def drink(s,c):
        g=s.g; w=c['w']; sp=g.ev("k=>{ const L=R3.dbg.cook.C; return null }",c['k']); SX=[-2.225,-1.975,-1.725,-1.475]; x=g.ev("k=>{ const S2=R3.dbg.cook.SP; return S2&&S2[k]?S2[k].x:null }",c['k']); x=x if x is not None else SX[c['k']%4]
        if not w: s.drag({'S':(-2.66,1.02,-.06),'M':(-2.54,1.05,-.012),'L':(-2.42,1.09,.036)}[c['s']],(x,1.05,-.24),800,450); return
        if w['at']=='hand' or w['at']=='drag': g.ev("k=>R3.cookAct('spot:'+k)",c['k']); g.adv(600); return
        if w['lid']: s.drag((x,1.04,-.24),(-2.46,.99,.25),800,650); return
        if w['fill']<.9:
            s.fresh(); q=s.P3(x,1.5,-.1); g.move(q[0],q[1],240); g.ms.down(); t=0
            while t<5200:
                g.adv(150); t+=150; f=g.ev("()=>{ const w=R3.dbg.cook.C.work; return w?w.fill:9 }")
                if f>=.93: break
            g.ms.up(); g.adv(300); return
        s.drag((-2.2,.975,.24),(x,{'S':1.09,'M':1.12,'L':1.15}[c['s']],-.24),700,450)
    # ---- the rag, the broom and the mop ----
    def clean(s):
        g=s.g; ty=g.ev("()=>R3.dbg.CLN.C.type"); g.adv(500); at=lambda x,y,ms=0: (lambda q: g.move(q[0],q[1],ms) if ms else (g.ms.move(q[0],q[1]),setattr(g,'mx',q[0]),setattr(g,'my',q[1])))(g.ev(CP,[x,y])); on=lambda: g.ev("()=>Clean.on")
        if ty=='table':
            for x,y in((300,220),(420,300),(480,230)):
                if not on(): return
                at(x,y,300); g.ms.down(); g.adv(60); g.ms.up(); g.adv(220)
            if on(): at(200,200,200); g.ms.down()
        i=0
        while on() and i<1100: r=(i//16)%7; c=i%16; c=c if r%2==0 else 15-c; at(120+c*35,110+r*56); g.adv(50); i+=1
        g.ms.up(); g.adv(300)
        if on(): s.say('cleaning fell back',ty); s.fall+=1; g.ev("()=>{ Clean.abort(); R3.closeDone() }")
    # ---- out the back, with him there ----
    def sneak(s):
        g=s.g; X=lambda: g.ev("()=>{ const D=R3.dbg,J=D.jess.position,m=D.man.position,A=D.AO||null; return {m:D.CL.man,mode:D.mode,on:D.CL.on,x:J.x,z:J.z,mx:m.x,mz:m.z,ph:D.ST.ph,st:D.ST.m,seen:D.CL.seen||0,t:D.CL.t.map(t=>[t.x,t.z,t.type]),stage:D.CL.stage,ov:!!document.querySelector('.ov.on'),cut:!!S.cutOn} }")
        v=X()
        if not v['t']: g.adv(200); return
        tx,tz,_=v['t'][0]; AX=s.ax; AZ=s.az; lx=v['x']-AX; tl=tx-AX; d=math.hypot(v['x']-tx,v['z']-tz)
        # where he is looking, and how well he could see each place on the way
        def risk(px,pz):
            mx,mz=v['mx']-AX,v['mz']-AZ; dd=math.hypot(px-mx,pz-mz)
            if dd<1.15: return 9
            if 3.25<px<5.25 and pz<-1.2: return 0
            if behind(mx,mz,px,pz): return 0
            if dd>6.7: return 0
            da=abs(math.atan2(math.sin(math.atan2(pz-mz,px-mx)-v['ph']),math.cos(math.atan2(pz-mz,px-mx)-v['ph'])))
            return 1+max(0,3-dd)*.4 if da<.86 else (.45 if da<1.25 else .1)+(.5 if dd<1.9 else 0)
        lz=v['z']-AZ; sgn=1 if tl>lx else -1; here=risk(lx,lz); hid=3.3<lx<5.2 and lz<-1.22; ahead=max(risk(lx+sgn*k,-1.6 if 2.6<lx+sgn*k<5.9 else min(lz,-1.1)) for k in (.35,.8,1.3))
        stay=False
        if hid and ahead>=.45: stay=True
        elif lx<1.2 and sgn>0 and here<1 and ahead>=1: stay=True
        if v['seen']>330 and not hid:   # get behind something
            hx=max(3.6,min(4.9,lx)); s.go(AX+hx,AZ-1.62); g.adv(150); return
        if stay: g.ev("()=>R3.dbg.go(R3.dbg.jess.position.x,R3.dbg.jess.position.z)"); g.adv(200); return
        if 2.4<lx+sgn*.6<5.6 and not(abs(lz+1.62)<.12): s.go(AX+max(2.6,min(5.6,lx+sgn*.9)),AZ-1.62)
        elif abs(tl-lx)>2.6: s.go(AX+lx+sgn*1.6,AZ-1.62)
        else: s.go(tx,tz)
        g.adv(150)
    # ---- one thing at a time ----
    def step(s):
        g=s.g; v=s.st(); D=s.day; k=json.dumps([v['ph'],v['ov'],v['tc'],v['cut'],v['idx'],v['talk'],v['ans'],v['k'],round(v['x'],1),round(v['z'],1),v['ft'][:40],v['bub'][:30],v['clk'],v['mode'],v['ci'] and [v['ci']['stage'],v['ci']['trash'],v['ci']['floor'],v['ci']['sweep'],v['ci']['stock']],len(s.trail),v['clean'],v['pt']])
        if k!=s.lk: s.lk=k; s.lastchg=g.t
        elif g.t-s.lastchg>75000: s.say('STUCK',{a:b for a,b in v.items() if b}); s.say('kitchen',g.ev("()=>{ const C=R3.dbg.cook.C; return JSON.stringify([S.pies.map(p=>[p.loc,p.bakes,p.cuts,!!p.baking]),S.boxes.length,S.cups.length,C.st,C.fin,C.lock,C.gr&&C.gr.t,C.auto,C.pour,C.work&&[C.work.at,C.work.fill,C.work.lid],C.cutting,S.blackout,S.paused,S.evType,S.cutOn,C.shutp&&1]) }"),s.g.ev(COOK),s.trail[-14:]); s.end='stuck'; g.still('./log/stuck_%d.png'%D); return
        if v['ph']!=s.tk: s.tk=v['ph']; s.dl0=g.t; s.say(v['clk'],v['mode'],v['ph'],'customer %d of %d'%(v['idx'],v['n']) if v['ph'] in('enter','talk','cook') else '','fear %.0f $%.2f'%(v['fear'],v['money']))
        if v['lord']:
            L=[i for i,q in enumerate(v['lr']) if not q[1]]
            if not L: g.adv(300); return
            s.read(len(g.ev("()=>document.getElementById('lordT').textContent")),1200,4500,26); pay=[i for i in L if v['lr'][i][0].lower().find('hand him')>=0]; i=pay[0] if pay else random.choice(L); s.say('landlord:',v['lr'][i][0][:70]); g.press('#lordR .rp:nth-child(%d)'%(i+1)); g.adv(500); return
        if v['ov']: s.overlay(v['ov']); return
        if v['tc']:
            g.adv(900)
            for _ in range(4): g.key('1',80); g.adv(240)
            g.adv(1600); return
        if v['ask'] and v['crp']:
            C=v['crp']; s.read(sum(len(x) for x in C),900,4200,20); i=s.choose(C); s.say('says:',C[i][:70]); g.press('#callR .rp:nth-child(%d)'%(i+1)); g.adv(300); return
        if v['ring']:
            s.rg=getattr(s,'rg',0) or g.t
            if g.t-s.rg>2400: g.press('#bPhone') or g.ev("()=>document.getElementById('bPhone').click()"); s.rg=0
            else: g.adv(300)
            return
        s.rg=0
        if v['cut'] or v['ph'] in('faint','over'): g.adv(400); return
        if v['mode'] in('home','yard') and v['hon']: s.home(v); return
        if v['mode']=='room' and 'news' not in s.did and v['ph'] in('enter','deliver') and not v['film'] and not v['paused'] and v['cm']:
            q=s.P(-4.25,2.25,-8.92); 
            if s.inb(q) and q[1]>50 and g.ev("q=>{ const e=document.elementFromPoint(q[0],q[1]); return !!e&&e.tagName==='CANVAS' }",q):
                g.click(q[0],q[1],420); g.adv(250)
                if g.ev("()=>document.getElementById('ovNews').classList.contains('on')"): s.did.add('news'); s.say('reads the news'); return
                s.nt=getattr(s,'nt',0)+1
                if s.nt>8: s.did.add('news'); s.say('news missed')
        ph=v['ph']
        if ph in('react','enter'): s.dstat['dl']=0
        if ph=='talk' and v['talk'] and v['rp']:
            T=g.ev("()=>[document.getElementById('bubble').textContent,[...document.querySelectorAll('#talk .rp')].map(b=>b.textContent)]"); key=T[0]+'|'.join(T[1]); 
            if key!=getattr(s,'tq',''): s.tq=key; s.read(len(T[0])*.55+sum(len(x) for x in T[1])*.6,900,6500,30); return
            i=s.choose(T[1]); g.press('#talk .rp:nth-child(%d)'%(i+1)) if g.box('#talk .rp:nth-child(%d)'%(i+1)) else g.key(str(i+1)); s.talked+=1; s.tq=''; g.adv(350); return
        if ph=='talk': 
            if g.t-s.lastchg>14000: g.key(' '); 
            g.adv(300); return
        if ph=='order' and v['ans']:
            key='o%s%s'%(v['idx'],v['bub']); 
            if key!=getattr(s,'oq',''): s.oq=key; s.read(len(v['bub']),1500,5500,34); return
            if 'what%d'%v['idx'] not in s.did and random.random()<.12 and g.box('#bWhat'): s.did.add('what%d'%v['idx']); g.press('#bWhat'); g.adv(500); return
            g.press('#bYes'); g.adv(300); return
        if ph=='cook':
            if v['k'] and g.ev("()=>document.getElementById('knock').classList.contains('on')&&!S.paused&&!S.cutOn"):
                g.adv(900); s.say('opens the back door'); g.press('#bDoor'); g.adv(1500); return
            if v['k'] and s.day%5==2 and 'back' not in s.did and g.ev("()=>R3.dbg.cook.C.st==='prep'&&(S.pies||[]).some(p=>p.loc==='table'&&p.tops.length>8)"):
                s.did.add('back'); s.fresh(); a=s.P3(-.235,.94,.24); g.move(a[0],a[1],500); g.ms.down(); g.adv(150); g.move(a[0]+g.W*.05,a[1]-24,500); g.adv(1500); g.move(a[0],a[1],500); g.ms.up(); g.adv(700); s.say('sets the pizza back down',g.ev("()=>S.pies.map(p=>p.loc)")); return
            if v['k']: s.cook()
            else: g.adv(250)
            return
        if ph=='deliver' and not v['busy'] and not v['film'] and not v['paused']:
            q=g.ev("()=>{ const c=S.cust, p=c&&c.spr&&c.spr.position; return p?[c.seat==null?-1:c.seat,...R3.dbg.P(p.x,1.3,p.z),p.x,p.z]:null }")
            if q:
                if q[0]<0:
                    if s.inb(q[1:3]): g.click(q[1],q[2],380); g.adv(300)
                    n=s.dstat['dl']=s.dstat.get('dl',0)+1
                    if g.t-s.dl0>12000 and g.ev("()=>S.phase")=='deliver': g.ev("()=>serve()"); s.dstat['dl']=0; s.fall+=1; s.say('serve fell back')
                else: s.go(q[3],q[4]); g.adv(300)
            else: g.adv(250)
            return
        if ph=='close' and v['ci']:
            if v['clean']: s.clean(); return
            if v['film'] or v['busy'] and v['mode']!='alley' or v['ci']['fz'] or v['jp']: g.adv(400); return
            if v['mode']=='alley' and v['ci']['man']: s.sneak(); return
            tg=g.ev("()=>{ const J=R3.dbg.jess.position; return R3.dbg.CL.t.map(t=>[t.x,t.z,t.type,Math.hypot(t.x-J.x,t.z-J.z)]).sort((a,b)=>a[3]-b[3])[0] }")
            if not tg: g.adv(250); return
            if v['busy']: g.adv(250); return
            p0=(v['x'],v['z']); s.go(tg[0],tg[1]); g.adv(400); p1=g.ev("()=>[R3.dbg.jess.position.x,R3.dbg.jess.position.z]")
            if math.hypot(p0[0]-p1[0],p0[1]-p1[1])<.02 and not g.ev("()=>Clean.on||!!S.cutOn"): 
                s.nm=getattr(s,'nm',0)+1
                if s.nm>3: g.key(random.choice('wasd'),350); s.nm=0
            return
        g.adv(300)
    def choose(s,C):
        for w,p in (('open the back door',1),('open it',1),('pull',1)):
            pass
        L=[c.lower() for c in C]
        if s.day==50:
            for i,c in enumerate(L):
                if s.want and any(w in c for w in s.want): return i
        for i,c in enumerate(L):
            if "how's your mom" in c or c.strip(' 0123456789')=='are you okay?': random.random(); return i
        r=random.random(); n=len(C); return 0 if r<.5 or n==1 else 1 if r<.8 or n==2 else random.randrange(n)
    want=('open the door','open it',"i'm going to open",'back door','pull','stand to the side','use ruth')
    # ---- her apartment and the lot ----
    def home(s,v):
        g=s.g; D=s.day
        if v['film'] or v['busy'] or not v['cm']: g.adv(400); return
        part='e' if v['eve'] else 'm'
        if v['mode']=='home':
            HX,HZ=180,0
            if g.ev("()=>document.getElementById('msB').classList.contains('on')") and len([x for x in s.did if x.startswith('ms'+part)])<(2 if part=='e' else 1):
                q='pet' if ('ms'+part+'talk' in s.did or (D+(part=='e'))%2==0 and 'ms'+part+'pet' not in s.did) else 'talk'; s.did.add('ms'+part+q); s.say('Miso:',q); g.press('#msB button[data-m="%s"]'%q); t=0; g.adv(900)
                while t<60000 and (g.ev("()=>document.getElementById('lord').classList.contains('on')||!!S.cutOn")):
                    B=g.ev("()=>[...document.querySelectorAll('#lordR .rp')].filter(b=>!b.disabled).map(b=>b.textContent)")
                    if B: s.read(len(g.ev("()=>document.getElementById('lordT').textContent")),1000,4000,24); i=s.choose(B); g.press('#lordR .rp:nth-child(%d)'%(i+1)); g.adv(400); t+=2500
                    else: g.adv(300); t+=300
                return
            if 'lap'+part not in s.did and g.ev("()=>!!R3.dbg.HM.t")and not(part=='m' and not g.ev("()=>R3.dbg.jess.userData.fit==='work'")) and not(part=='e' and not g.ev("()=>R3.dbg.jess.userData.fit==='sleep'")):
                s.did.add('lap'+part); s.go(HX+5.75,HZ-1.55,6000); g.adv(300)
                for y in (.95,1.02,.88):
                    q=s.P(HX+5.85,y,HZ-2.45)
                    if s.inb(q): g.click(q[0],q[1],350); g.adv(700)
                    if g.ev("()=>R3.dbg.HM.lapOn"): s.say('reads the laptop'); return
                g.ev("()=>{ R3.dbg.og.yaw=0; R3.dbg.og.pitch=.35; R3.dbg.og.dist=3.4 }"); g.adv(700); q=s.P(HX+5.85,.95,HZ-2.45); g.click(q[0],q[1],350) if s.inb(q) else None; g.adv(700); s.say('laptop on second try' if g.ev("()=>R3.dbg.HM.lapOn") else 'laptop missed'); return
            if part=='e' and D%4==1 and 'tv' not in s.did and g.ev("()=>R3.dbg.jess.userData.fit==='sleep'"):
                s.did.add('tv'); s.go(HX+6.2,HZ+.4,6000); g.adv(400)
                if g.ev("()=>document.getElementById('tvB').classList.contains('on')"):
                    s.say('watches TV'); g.press('#tvB'); g.adv(16000); g.press('#tvCh button:last-child'); g.adv(13000); g.press('#tvB'); g.adv(1500)
                else: s.say('no TV button')
                return
            if v['t'] and v['t'][2] and math.hypot(v['t'][0]-v['x'],v['t'][1]-v['z'])<1.6:
                q=s.P(HX+3.9,.5,HZ-2.0); 
                if s.inb(q): g.click(q[0],q[1],350); g.adv(500)
                s.bd=getattr(s,'bd',0)+1
                if s.bd>4: g.ev("()=>{ const t=R3.dbg.HM.t; if(t) t.ask=0 }"); s.say('bed fell back')
                return
        elif part=='m' and D%2==0 and 'nb' not in s.did and g.ev("()=>!!R3.dbg.HM.t"):
            YX,YZ=240,0; n=DOORS[(D//2-1)%4]; s.did.add('nb')
            if n[0]=='2B': s.go(YX+n[1],YZ+n[2],9000)
            else: s.go(YX+9.0,YZ+.8,14000); s.go(YX+9.0,YZ+2.4,6000); s.go(YX+n[1],YZ+2.4,14000); s.go(YX+n[1],YZ+n[2],6000)
            g.adv(300)
            if g.ev("()=>document.getElementById('nbB').classList.contains('on')"):
                s.say('knocks at',n[0]); g.press('#nbB'); t=0
                while t<9000 and not g.ev("()=>document.getElementById('lord').classList.contains('on')"): g.adv(250); t+=250
                t=0
                while t<120000 and g.ev("()=>!!R3.dbg.HM.nb||document.getElementById('lord').classList.contains('on')"):
                    B=g.ev("()=>[...document.querySelectorAll('#lordR .rp')].filter(b=>!b.disabled).map(b=>b.textContent)"); 
                    if B: s.read(len(g.ev("()=>document.getElementById('lordT').textContent")),1000,4000,24); i=s.choose(B); g.press('#lordR .rp:nth-child(%d)'%(i+1)); g.adv(400); t+=2500
                    else: g.adv(300); t+=300
            else: s.say('no door to knock on at',n[0])
            if n[0]!='2B': s.go(YX+n[1],YZ+2.6,6000)
            return
        if v['t']: s.go(v['t'][0],v['t'][1]); g.adv(300)
        else: g.adv(250)
