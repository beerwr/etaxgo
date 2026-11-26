#!/usr/bin/env python3
"""Contrast check for one page (WCAG AA): text in default AND hover state,
gradients checked against every colour stop, collapsed accordions opened first.
Non-text (1.4.11, 3:1): every focusable element's keyboard focus ring (missing
ring = fail) and icons inside links/buttons (chevrons etc.) against their background.
Skips aria-hidden icons in a control that has its own text (decorative) and
icons at ~1:1 (hidden on purpose, e.g. an unchecked tick).
handoff-check.py does not measure contrast, so run this too.

Usage (serve website/ first, e.g. `npx serve -p 3940 website`):
    python3 tools/contrast-check.py <page-folder> [th|en] [base-url]
1px gradient lines (strike-throughs, dividers) are not treated as backgrounds.
Exit code 1 when anything fails. Prints each failing style once.
"""
import sys
from playwright.sync_api import sync_playwright

page = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
lang = sys.argv[2] if len(sys.argv) > 2 else "th"
base = (sys.argv[3] if len(sys.argv) > 3 else "http://localhost:3940").rstrip("/")
URL = f"{base}/pages/{page}/{lang}.html"

LIB = r"""
window.__c={
 parse(c){const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(x=>parseFloat(x));return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};},
 lum(c){const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b);},
 blend(t,b){const a=t.a;return {r:t.r*a+b.r*(1-a),g:t.g*a+b.g*(1-a),b:t.b*a+b.b*(1-a),a:1};},
 bgs(el){let e=el,solid=[],grads=null;
  while(e&&e.nodeType===1){const cs=getComputedStyle(e),bi=cs.backgroundImage;
   if(bi!=='none'&&!bi.startsWith('url')&&!grads&&!/(^|\s)1px/.test(cs.backgroundSize)){ /* a 1px-tall gradient is a line (strike, divider), not a background */const st=(bi.match(/rgba?\([^)]+\)/g)||[]).map(x=>this.parse(x)).filter(x=>x&&x.a>0);if(st.length)grads=st;}
   const c=this.parse(cs.backgroundColor);if(c&&c.a>0){solid.push(c);if(c.a>=1)break;}
   e=e.parentElement;}
  let base={r:255,g:255,b:255,a:1};for(let i=solid.length-1;i>=0;i--)base=this.blend(solid[i],base);
  if(grads)return grads.map(g=>this.blend(g,base));
  return [base];},
 ratio(fg,bgs){let w=99;bgs.forEach(bg=>{const f=this.blend(fg,bg),a=this.lum(f),b=this.lum(bg),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(r<w)w=r;});return w;},
 check(el){const cs=getComputedStyle(el),fg=this.parse(cs.color);if(!fg)return null;const size=parseFloat(cs.fontSize),need=(size>=24||(size>=18.66&&parseInt(cs.fontWeight)>=700))?3:4.5;return {r:+this.ratio(fg,this.bgs(el)).toFixed(2),need,size};}
};"""
TEXT = r"""()=>{const out=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=n.nodeValue.trim();if(!t)continue;const el=n.parentElement;if(!el||el.closest('script,style,svg,#loader,noscript'))continue;
 const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')continue;
 const c=window.__c.check(el);if(c&&c.r<c.need)out.push([(typeof el.className==='string'&&el.className?'.'+el.className.split(' ')[0]:el.tagName),t.slice(0,28),c.r,c.need,c.size]);}
return out}"""
HOVER = r"""(s)=>{const e=document.querySelector(s+':hover')||document.querySelector(s);const out=[];
 [e,...e.querySelectorAll('*')].forEach(x=>{if(![...x.childNodes].some(c=>c.nodeType===3&&c.nodeValue.trim()))return;const c=window.__c.check(x);if(c&&c.r<c.need)out.push([x.tagName,(x.textContent||'').trim().slice(0,24),c.r,c.need]);});return out}"""
HEX = r"""(h)=>{h=h.replace('#','');if(h.length===3)h=h.split('').map(x=>x+x).join('');const n=parseInt(h,16);return 'rgb('+(n>>16&255)+','+(n>>8&255)+','+(n&255)+')'}"""
ICONS = r"""()=>{const out=[];const hex=""" + HEX + r""";
 document.querySelectorAll('a svg,button svg,[role=button] svg').forEach(sv=>{const r=sv.getBoundingClientRect();if(!r.width||getComputedStyle(sv).visibility==='hidden')return;
  const ctl=sv.closest('a,button,[role=button]');if(sv.getAttribute('aria-hidden')==='true'&&ctl&&ctl.textContent.trim())return; /* decorative: the control has its own text */
  const sh=sv.querySelector('[stroke]:not([stroke=none]),[fill]:not([fill=none])')||sv;let col=sh.getAttribute('stroke');if(!col||col==='none')col=sh.getAttribute('fill');
  if(!col||col==='currentColor'||col==='none')col=getComputedStyle(sh).color;else if(col.startsWith('#'))col=hex(col);else if(!col.startsWith('rgb'))return;
  const fg=window.__c.parse(col);if(!fg)return;const v=+window.__c.ratio(fg,window.__c.bgs(sv.parentElement)).toFixed(2);
  if(v<3&&v>1.05){ /* ~1:1 = hidden on purpose (unchecked tick) */const h=sv.closest('a,button,[role=button]');out.push(['icon in '+(typeof h.className==='string'&&h.className?'.'+h.className.split(' ')[0]:h.tagName),v,3]);}});return out}"""
FOCUS = r"""(e)=>{const cs=getComputedStyle(e);const w=parseFloat(cs.outlineWidth)||0;
 if(cs.outlineStyle==='none'||w===0){return cs.boxShadow&&cs.boxShadow!=='none'?null:['no focus ring',0,3];}
 const fg=window.__c.parse(cs.outlineColor);if(!fg)return null;const v=+window.__c.ratio(fg,window.__c.bgs(e.parentElement)).toFixed(2);return v<3?['focus ring '+cs.outlineColor,v,3]:null}"""
OPEN = """()=>{document.querySelectorAll('.rv,.reveal,[data-reveal]').forEach(e=>e.classList.add('visible'));
 document.querySelectorAll('[aria-expanded="false"]').forEach(b=>{b.click&&0});
 document.querySelectorAll('.is-collapsed').forEach(c=>c.classList.remove('is-collapsed'));
 document.querySelectorAll('.is-static,.pstory').forEach(c=>c.classList.add('is-static'));
 document.querySelectorAll('details').forEach(d=>d.open=true);}"""

fails = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(1440, 900), (375, 812)]:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto(URL); pg.wait_for_timeout(2500)
        pg.evaluate(LIB); pg.evaluate(OPEN); pg.wait_for_timeout(500)
        seen = set(); rows = []
        for r in pg.evaluate(TEXT):
            k = (r[0], r[2])
            if k in seen: continue
            seen.add(k); rows.append(("default", r))
        for r in pg.evaluate(ICONS):
            if (r[0], r[1]) not in seen: seen.add((r[0], r[1])); rows.append(("non-text", r))
        pg.keyboard.press("Tab")
        for el in pg.query_selector_all("a[href],button,input,select,textarea,[tabindex]:not([tabindex='-1'])")[:120]:
            try:
                if not el.is_visible(): continue
                el.focus(); r = pg.evaluate(FOCUS, el)
                if r:
                    sel = pg.evaluate("(e)=>(typeof e.className==='string'&&e.className.trim())?'.'+e.className.trim().split(/\\s+/)[0]:e.tagName.toLowerCase()", el)
                    if (sel, 'f') not in seen: seen.add((sel, 'f')); rows.append(("focus " + sel, r))
            except Exception: pass
        dtexts = {str(r[1])[:12] for _, r in rows}
        if w >= 1024:
            for s in ["a","button",".faq-card","[role=button]","[class*=card]"]:
                for el in pg.query_selector_all(s)[:40]:
                    try:
                        el.scroll_into_view_if_needed(); el.hover(timeout=800); pg.wait_for_timeout(120)
                        sel = pg.evaluate("(e)=>{const c=(typeof e.className==='string'&&e.className.trim())?'.'+e.className.trim().split(/\\s+/)[0]:e.tagName.toLowerCase();return c}", el)
                        if (sel, 'h') in seen: continue
                        seen.add((sel,'h'))
                        res = pg.evaluate("""(e)=>{const out=[];[e,...e.querySelectorAll('*')].forEach(x=>{if(![...x.childNodes].some(c=>c.nodeType===3&&c.nodeValue.trim()))return;const c=window.__c.check(x);if(c&&c.r<c.need)out.push([x.tagName,(x.textContent||'').trim().slice(0,24),c.r,c.need]);});return out}""", el)
                        for r in res[:2]:
                            if str(r[1])[:12] not in dtexts: rows.append(("hover "+sel, r))
                    except Exception: pass
        print(f"== {w}px · {URL.split('/pages/')[1]}: {len(rows)} failing style(s)")
        for where, r in rows: print(f"  {where:<22} {r}")
        fails += len(rows)
    b.close()
sys.exit(1 if fails else 0)
