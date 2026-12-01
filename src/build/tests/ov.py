import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await b.new_page(viewport={'width':1400,'height':1000})
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(5000)
        r=await m.evaluate("""()=>{const ps=[...document.querySelectorAll('#print .page')];const out=[];
          window.__book.overflow.forEach(n=>{const p=ps[n-1];document.body.appendChild(p);const i=p.firstChild;
           out.push({n,fz:p.style.getPropertyValue('--fz'),sh:i.scrollHeight,ch:i.clientHeight,ents:[...p.querySelectorAll('.ent')].map(e=>e.dataset.t+':'+Math.round(e.getBoundingClientRect().height))})});return out}""")
        print(r); await b.close()
asyncio.run(main())
