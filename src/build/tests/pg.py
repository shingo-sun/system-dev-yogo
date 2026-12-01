import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await b.new_page(viewport={'width':1200,'height':900}); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(4000)
        r=await m.evaluate("""()=>{const ps=[...document.querySelectorAll('.page')];let over=[];ps.forEach((p,i)=>{const c=p.querySelector('.body')||p; if(c.scrollHeight>c.clientHeight+1) over.push(i+1)});
          const miss=[...document.querySelectorAll('.pg[data-ref]')].filter(x=>!x.textContent.trim()||x.textContent=='000').length; return {pages:ps.length,over,miss}}""")
        print(r,errs); await b.close()
asyncio.run(main())
