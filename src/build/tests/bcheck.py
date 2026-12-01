import asyncio,json,sys
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[]
        d=await b.new_page(viewport={'width':1400,'height':1000}); d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto(F); await d.wait_for_timeout(2500)
        info=await d.evaluate('window.__book'); print(json.dumps(info,ensure_ascii=False))
        kinds=await d.evaluate("[...document.querySelectorAll('#print .page')].map(p=>p.dataset.kind)")
        from itertools import groupby
        i=1;out=[]
        for k,g in groupby(kinds):
            n=len(list(g)); out.append(f'{k}:{i}-{i+n-1}'); i+=n
        print(out)
        await d.screenshot(path='b1.png')
        print('errors',errs); await b.close()
asyncio.run(main())
