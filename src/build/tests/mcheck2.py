import asyncio,json
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[]
        ctx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2)
        m=await ctx.new_page(); m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto(F); await m.wait_for_timeout(2500)
        await m.tap('#m .tm[data-id] .ck >> nth=0'); await m.tap('#m .tm[data-id] .ck >> nth=2'); await m.wait_for_timeout(200)
        print('progress', await m.inner_text('#ptx'))
        await m.screenshot(path='s1.png')
        await m.tap('#m .tm[data-id] .op >> nth=7'); await m.wait_for_timeout(400); await m.screenshot(path='s2.png')
        await m.tap('#sc .rels button >> nth=0'); await m.wait_for_timeout(300); print('opened rel:', await m.inner_text('#sc .t'))
        await m.tap('#sc .acts .rd'); await m.wait_for_timeout(200); print('progress2', await m.inner_text('#ptx'))
        await m.tap('#sc .cl'); await m.wait_for_timeout(300)
        await m.tap('#fl .uf'); await m.wait_for_timeout(300); print('unread hit', await m.inner_text('#hit'))
        # reload keeps checks
        await m.reload(); await m.wait_for_timeout(2500); print('after reload', await m.inner_text('#ptx'))
        # desktop same context (shares localStorage) 
        d=await ctx.new_page(); await d.set_viewport_size({'width':1400,'height':1000})
        await d.goto(F); await d.wait_for_timeout(2500)
        await d.evaluate("localStorage.setItem('sdg-view','p')"); await d.reload(); await d.wait_for_timeout(2500)
        await d.click('#jump button:has-text("目次")'); await d.wait_for_timeout(300)
        print('info', await d.inner_text('#info'))
        await d.screenshot(path='s3.png')
        await d.click('#stage .w[data-go] >> text=Auth0'); await d.wait_for_timeout(300)
        print('after toc click', await d.inner_text('#info')); await d.screenshot(path='s4.png')
        print('errors',errs); await b.close()
asyncio.run(main())
