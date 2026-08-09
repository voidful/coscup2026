import os,pathlib,json,sys
os.environ['LD_LIBRARY_PATH']='/tmp/stublibs'
from playwright.sync_api import sync_playwright
deck=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'harness-talk.html').resolve()
ids=[s['id'] for s in json.load(open('slide_data.json'))['slideData']]
JS="""()=>{const out=[];const s=document.querySelector('#deck .slide');
 const walk=(el)=>{
   const cs=getComputedStyle(el);
   if((cs.overflowY==='hidden'||cs.overflowY==='clip')&&el.scrollHeight-el.clientHeight>1)
     out.push({sel:el.tagName+'.'+(el.className||'').split(' ').slice(0,2).join('.'),
               over:el.scrollHeight-el.clientHeight, h:el.clientHeight});
   for(const c of el.children) walk(c);};
 walk(s);
 // 只留最外層（避免重複回報巢狀）
 return out;}"""
levels=[0,5,10,15]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox','--disable-gpu'])
    pg=b.new_page(viewport={'width':1400,'height':900}); pg.goto(deck.as_uri()); pg.wait_for_timeout(1000)
    for lv in levels:
        pg.evaluate("""lv=>{let st=document.getElementById('stress');
          if(!st){st=document.createElement('style');st.id='stress';document.head.appendChild(st);}
          st.textContent = lv? `#deck .slide{font-size:${100+lv}%}`:'';}""",lv)
        pg.wait_for_timeout(300)
        bad=[]
        for i in range(len(ids)):
            pg.evaluate("i=>goTo(i)",i); pg.wait_for_timeout(160)
            r=pg.evaluate(JS)
            if r: bad.append((i+1,ids[i],r[:2]))
        print(f"=== 字級 +{lv}% ===")
        if not bad: print("  無裁切")
        for i,idn,r in bad:
            print("  %-3d %-24s %s"%(i,idn,"; ".join(f"{x['sel']} 少 {x['over']}px" for x in r)))
    b.close()
