import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語_目次_v2.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[]
        m=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2)
        m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto(F); await m.wait_for_timeout(800)
        await m.tap('#fl button.nf'); await m.wait_for_timeout(300)
        print('new shown', await m.evaluate("[...document.querySelectorAll('#m .tm:not([hidden]) .t')].map(x=>x.textContent)"))
        await m.screenshot(path='n1.png')
        await m.tap('#m .tm:not([hidden]) button >> nth=0'); await m.wait_for_timeout(400); await m.screenshot(path='n2.png')
        d=await b.new_page(viewport={'width':1400,'height':1000}); d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto(F); await d.wait_for_timeout(800); await d.screenshot(path='n3.png')
        print('a5 new', await d.evaluate("document.querySelectorAll('#print .w.new').length"))
        # 8日後をまねる
        f=await b.new_page(viewport={'width':390,'height':844},is_mobile=True)
        await f.add_init_script("const _N=Date.now; Date.now=()=>_N()+8*864e5;")
        await f.goto(F); await f.wait_for_timeout(800)
        print('after 8 days: mobile new', await f.evaluate("document.querySelectorAll('#m .tm.new').length"), 'a5 new', await f.evaluate("document.querySelectorAll('#print .w.new').length"), 'chip', await f.evaluate("!!document.querySelector('#fl .nf')"))
        print('errors',errs); await b.close()
asyncio.run(main())
