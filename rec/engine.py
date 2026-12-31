# engine: the game on a clock of our own, as fast as it will go, with a picture every so often
import base64, json, math, os, random, subprocess, time
from playwright.sync_api import sync_playwright
THREE=open('three.min.js').read()+'''
;(()=>{ const W=THREE.WebGLRenderer; window.__draw=0; THREE.WebGLRenderer=function(o){ const r=new W(Object.assign({},o,{antialias:false})), f=r.render.bind(r); window.__rd=r; r.render=(a,b)=>{ if(window.__draw!==1){ if(!r.getRenderTarget()){ if(window.__draw===2){ a.updateMatrixWorld(); if(!b.parent) b.updateMatrixWorld() } return } try{ if(R3.dbg.HM.mir) return }catch(e){} } f(a,b) }; return r } })();'''
CLOCK=r"""
(()=>{ const RD=Date, rST=window.setTimeout.bind(window); let now=0, id=1; const E0=RD.UTC(2026,11,31,1,0,0), T=new Map(); window.__errs=[];
 class FD extends RD{ constructor(...a){ if(a.length) super(...a); else super(E0+__SKEW+now) } static now(){ return E0+__SKEW+now } } const __SKEW=0; window.Date=FD; performance.now=()=>now;
 window.setTimeout=(f,d,...a)=>{ T.set(id,{t:now+Math.max(0,+d||0),f:f,a:a}); return id++ }; window.setInterval=(f,d,...a)=>{ const p=Math.max(1,+d||0); T.set(id,{t:now+p,f:f,a:a,p:p}); return id++ }; window.clearTimeout=window.clearInterval=i=>{ T.delete(i) };
 window.requestAnimationFrame=f=>{ T.set(id,{t:(Math.floor(now/50)+1)*50,f:()=>f(now),a:[]}); return id++ }; window.cancelAnimationFrame=i=>{ T.delete(i) };
 /* pictures that are still being decoded hold the clock */ let pend=0; const D=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src'); Object.defineProperty(HTMLImageElement.prototype,'src',{get:D.get,set(v){ D.set.call(this,v); if(v&&!this.complete){ pend++; let k=0; const d=()=>{ if(!k){ k=1; pend-- } }; this.addEventListener('load',d,{once:true}); this.addEventListener('error',d,{once:true}) } }});
 const mc=new MessageChannel(), q=[]; mc.port1.onmessage=()=>q.shift()(); const tick=()=>new Promise(r=>{ q.push(r); mc.port2.postMessage(0) });
 /* the page's own fades and shakes run on this clock as well */ const A0=new WeakMap(); let lastA=-1; const anim=()=>{ if(!document.documentElement) return; for(const a of document.getAnimations()){ try{ let t0=A0.get(a); if(t0===undefined){ t0=now; A0.set(a,t0); a.pause() } const e=a.effect&&a.effect.getComputedTiming().endTime, c=now-t0; if(c>=e) a.finish(); else a.currentTime=c }catch(e){} } };
 window.__adv=async ms=>{ const end=now+ms; for(;;){ if(pend>0){ let n=0; while(pend>0&&n++<900) await new Promise(r=>rST(r,2)); pend=0 } let b=null,bk=0; for(const [k,v] of T) if(v.t<=end&&(!b||v.t<b.t||v.t===b.t&&k<bk)){ b=v; bk=k } if(!b) break; if(b.t>now) now=b.t; { const k=Math.floor(now/50); if(k!==lastA){ lastA=k; anim() } } if(b.p) b.t=now+b.p; else T.delete(bk); try{ if(typeof b.f==='function') b.f(...b.a) }catch(e){ __errs.push(String(e&&e.stack||e).slice(0,300)) } await tick() } now=end; anim(); return now };
 window.__now=()=>now;
 const dum=()=>{ const f=function(){}; let me; return me=new Proxy(f,{get(t,k){ if(typeof k==='symbol') return k===Symbol.toPrimitive?()=>0:undefined; if(k==='then') return undefined; if(k==='value') return 0; if(!(k in t)||k==='name'||k==='length') t[k]=dum(); return t[k] },set(t,k,v){ if(k!=='value') t[k]=v; return true },apply(){ return me } }) };
 class AC{ constructor(){ this.state='running'; this.sampleRate=4000; this.destination=dum() } get currentTime(){ return now/1000 } resume(){ return Promise.resolve() } suspend(){ return Promise.resolve() } createBuffer(c,n,r){ const d=Array.from({length:c},()=>new Float32Array(n)); return {getChannelData:i=>d[i],duration:n/r,length:n,sampleRate:r,numberOfChannels:c} } } for(const k of ['Gain','BiquadFilter','Oscillator','BufferSource','StereoPanner','DynamicsCompressor','Analyser','Convolver','Delay','WaveShaper','Panner']) AC.prototype['create'+k]=dum; window.AudioContext=window.webkitAudioContext=AC;
 const FN={}; window.__ev=async(ms,src,a)=>{ if(ms) await __adv(ms); const f=FN[src]||(FN[src]=(0,eval)('('+src+')')); return f(a) };
 /* the same dice every time */ let sd=1; window.__seed=n=>{ sd=n>>>0 }; Math.random=()=>{ sd|=0; sd=sd+0x6D2B79F5|0; let t=Math.imul(sd^sd>>>15,1|sd); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296 };
})();
"""
FPS=12.5; SPEED=10
class Dev:
    # the clock is always caught up before a finger moves
    def __init__(s,g,d): s.g=g; s.d=d
    def __getattr__(s,k):
        f=getattr(s.d,k); g=s.g
        def go(*a,**q): g.flush(); return f(*a,**q)
        return go
class Eng:
    def __init__(s,p,render,out=None,W=854,H=480,save=None,ck=None,seed=1,game=None):
        s.W,s.H,s.render=W,H,render; s.F=int(1000*SPEED/FPS); s.t=0; s.pend=0; s.nf=0; s.mx,s.my=W/2,H/2
        s.b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--disable-background-timer-throttling'])
        s.pg=s.b.new_page(viewport={'width':W,'height':H}); s.errs=[]; s.ms=Dev(s,s.pg.mouse); s.kb=Dev(s,s.pg.keyboard); s.pg.on('pageerror',lambda e:s.errs.append(str(e)))
        s.pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript')); s.pg.route('**/fonts.googleapis.com/**',lambda r:r.abort()); s.pg.route('**/fonts.gstatic.com/**',lambda r:r.abort())
        s.pg.add_init_script(CLOCK)
        if save: s.pg.add_init_script("try{ if(!sessionStorage.__in){ sessionStorage.__in=1; localStorage.clear(); localStorage.setItem('gsp-save2',%s); %s } }catch(e){}"%(json.dumps(save),("localStorage.setItem('gsp-ck',%s)"%json.dumps(ck)) if ck else ''))
        s.pg.goto('file://'+(game or os.environ.get('GAME','/home/claude/index.html'))); s.ev("()=>{ __seed(%d) }"%seed); random.seed(seed); s.cdp=s.pg.context.new_cdp_session(s.pg); s.ff=None
        s.ev("async()=>{ await __adv(1200); R3.dbg.lockQ=1; R3.dbg.quality(1); R3.dbg.still=0; const c=document.createElement('div'); c.id='fc'; c.style.cssText='position:fixed;left:0;top:0;width:0;height:0;z-index:9999;pointer-events:none'; c.innerHTML='<svg width=\"22\" height=\"28\" viewBox=\"0 0 22 28\" style=\"display:block;filter:drop-shadow(0 1px 2px #000a)\"><path d=\"M2 1 L2 21 L7 16.4 L10.4 24.6 L14 23 L10.6 15 L17.6 15 Z\" fill=\"#fff\" stroke=\"#111\" stroke-width=\"1.6\" stroke-linejoin=\"round\"/></svg>'; document.body.appendChild(c); addEventListener('mousemove',e=>{ c.style.left=e.clientX+'px'; c.style.top=e.clientY+'px' },true); addEventListener('mousedown',()=>{ c.style.transform='scale(.8)' },true); addEventListener('mouseup',()=>{ c.style.transform='' },true) }")
        s.ev("async()=>{ const n=__now(), F=%d; await __adv(F-n%%F) }"%s.F); s.pend=0; s.t=0
        if render:
            s.ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','29','-pix_fmt','yuv420p','-g',str(FPS*10),'-movflags','+faststart',out],stdin=subprocess.PIPE)
    def ev(s,j,a=None): ms,s.pend=s.pend,0; return s.pg.evaluate("q=>__ev(q[0],q[1],q[2])",[ms,j,a])
    def flush(s):
        if s.pend: ms,s.pend=s.pend,0; s.pg.evaluate("ms=>__adv(ms)",ms)
    def adv(s,ms):
        ms=max(1,int(round(ms)))
        while ms>0:
            left=s.F-(s.t%s.F)
            if left>ms: s.pend+=ms; s.t+=ms; return
            # a picture is drawn on the last tick of the way there
            s.pg.evaluate("async a=>{ if(a[0]>0) await __adv(a[0]); __draw=a[1]; await __adv(1); __draw=0 }",[s.pend+left-1,1 if s.render else 2]); s.pend=0; s.t+=left; ms-=left
            if s.render: s.shot()
    def shot(s):
        d=s.cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':84,'optimizeForSpeed':True}); s.ff.stdin.write(base64.b64decode(d['data'])); s.nf+=1
    def still(s,path): s.ev("async()=>{ __draw=1; await __adv(100); __draw=0 }"); s.t+=100; s.pg.screenshot(path=path)
    # ---- a hand on the mouse ----
    def move(s,x,y,ms=160):
        n=max(1,int(ms/40)); x0,y0=s.mx,s.my
        for i in range(1,n+1): k=i/n; k=k*k*(3-2*k); s.ms.move(x0+(x-x0)*k,y0+(y-y0)*k); s.adv(ms/n)
        s.mx,s.my=x,y
    def click(s,x,y,ms=200): s.move(x,y,ms); s.ms.down(); s.adv(70); s.ms.up(); s.adv(90)
    def box(s,sel): return s.ev("q=>{ const e=document.querySelector(q); if(!e) return null; e.scrollIntoView({block:'nearest'}); const r=e.getBoundingClientRect(); return r.width?[r.left+r.width/2,r.top+r.height/2,r.width,r.height]:null }",sel)
    def press(s,sel,ms=260):
        b=s.box(sel)
        if not b: return False
        s.click(b[0],b[1],ms); return True
    def key(s,k,ms=80): s.kb.down(k); s.adv(ms); s.kb.up(k)
    def close(s):
        if s.ff: s.ff.stdin.close(); s.ff.wait()
        s.b.close()
