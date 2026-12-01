import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#m .tm[data-id] .op >> nth=0'); await m.wait_for_timeout(300)
        a=await m.inner_text('#sc .t'); await m.tap('#sc .nx'); await m.wait_for_timeout(300); b2=await m.inner_text('#sc .t')
        await m.screenshot(path='/tmp/nx.png')
        await m.tap('#sc .xc'); await m.wait_for_timeout(300)
        print(a,'->',b2,'open after x:',await m.evaluate("document.getElementById('sheet').classList.contains('on')"),errs)
        await b.close()
asyncio.run(main())
