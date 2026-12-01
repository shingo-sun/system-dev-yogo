import asyncio,collections
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await b.new_page(viewport={'width':1400,'height':1000}); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(5000)
        r=await m.evaluate("""()=>{const B=window.__book;const fz=[...document.querySelectorAll('#print .page')].map(p=>p.style.getPropertyValue('--fz')).filter(x=>x);
          const c={};fz.forEach(x=>c[x]=(c[x]||0)+1);return {pages:B.pages,over:B.overflow,unres:B.unresolved.length,fz:c}}""")
        print(r,errs); await b.close()
asyncio.run(main())
