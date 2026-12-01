import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#m .tm[data-id] .op >> nth=0'); await m.wait_for_timeout(500)
        print('speaker', await m.locator('#sc .sp').count(), 'diagram', await m.locator('#sc .dgm').count(), errs)
        await m.screenshot(path='/tmp/sheet.png')
        await b.close()
asyncio.run(main())
