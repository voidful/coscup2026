import os, sys, json, pathlib
os.environ['LD_LIBRARY_PATH'] = '/tmp/stublibs'
from playwright.sync_api import sync_playwright

deck = pathlib.Path(sys.argv[1]).resolve()
shots = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "shots"); shots.mkdir(exist_ok=True)
JS = """(i)=>{
  const d=document.querySelector('#deck'), s=d.querySelector('.slide');
  if(!s) return {err:'no slide'};
  const r={i, cls:s.className, sy:s.scrollHeight-s.clientHeight, sx:s.scrollWidth-s.clientWidth,
           broken:[...document.images].filter(im=>im.complete&&im.naturalWidth===0).length,
           dox:0, doy:0, small:[], worst:''};
  const sb=s.getBoundingClientRect();
  for(const el of s.querySelectorAll('*')){
    const b=el.getBoundingClientRect();
    if(b.width===0&&b.height===0) continue;
    const ox=Math.max(0, Math.round(b.right-sb.right), Math.round(sb.left-b.left));
    const oy=Math.max(0, Math.round(b.bottom-sb.bottom), Math.round(sb.top-b.top));
    if(ox>r.dox){r.dox=ox;}
    if(oy>r.doy){r.doy=oy; r.worst=(el.tagName+'.'+(el.className||'')).slice(0,60);}
    const fs=parseFloat(getComputedStyle(el).fontSize);
    if(fs&&fs<14&&el.textContent.trim()&&el.children.length===0) r.small.push(el.tagName+':'+fs+':'+el.textContent.trim().slice(0,20));
  }
  // real visible words on slide face
  for(const el of s.querySelectorAll('*')){const cs=getComputedStyle(el);
    if((cs.overflowY==='hidden'||cs.overflowY==='clip')&&el.scrollHeight-el.clientHeight>1){
      r.doy=Math.max(r.doy, el.scrollHeight-el.clientHeight);
      r.worst='CLIP '+el.tagName+'.'+(el.className||'').split(' ')[0];}}
  r.words=(s.innerText||'').trim().split(/\\s+/).filter(Boolean).length;
  const t=s.querySelector('h2.title'); if(t){const cs=getComputedStyle(t); r.tlines=Math.round(t.getBoundingClientRect().height/parseFloat(cs.lineHeight));}
  r.cjk=(s.innerText.match(/[\\u4e00-\\u9fff]/g)||[]).length;
  return r;
}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox', '--disable-gpu'])
    pg = b.new_page(viewport={'width': 1400, 'height': 900}, device_scale_factor=1)
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
    pg.goto(deck.as_uri()); pg.wait_for_timeout(1400)
    n = pg.evaluate("slides.length")
    rows = []
    for i in range(n):
        pg.evaluate("i=>goTo(i)", i); pg.wait_for_timeout(320)
        r = pg.evaluate(JS, i); rows.append(r)
        pg.locator('#deck').screenshot(path=str(shots / ('s%02d.png' % (i + 1))))
    b.close()
bad = 0
print("%-3s %-26s %5s %5s %5s %5s %5s %6s %3s %s" % ("#", "id", "sy", "sx", "dox", "doy", "words","cjk","tl","flags"))
data = json.load(open('slide_data.json'))['slideData']
for r in rows:
    sid = data[r['i']]['id']
    f = []
    if r['sy'] > 0 or r['doy'] > 0: f.append('VOVER'); bad += 1
    if r['sx'] > 0 or r['dox'] > 0: f.append('HOVER'); bad += 1
    if r['broken']: f.append('IMG')
    if r['small']: f.append('SMALL:' + r['small'][0])
    if 'density' in r['cls']: f.append(r['cls'].split()[-1])
    print("%-3d %-26s %5d %5d %5d %5d %5d %6d %3d %s %s" % (
        r['i'] + 1, sid, r['sy'], r['sx'], r['dox'], r['doy'], r['words'], r['cjk'], r.get('tlines',0),
        ' '.join(f), r['worst'] if r['doy'] else ''))
print("\nconsole errors:", errs[:5] if errs else "none")
print("BAD:", bad)
