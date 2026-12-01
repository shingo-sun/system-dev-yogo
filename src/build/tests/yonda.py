import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(2500)
        await m.tap('#m .tm[data-id] .lvp >> nth=0'); await m.wait_for_timeout(200)
        await m.tap('#m .tm[data-id] .lvp >> nth=1'); await m.tap('#m .tm[data-id] .lvp >> nth=1'); await m.wait_for_timeout(200)
        await m.screenshot(path='y_list.png')
        await m.tap('#m .tm[data-id] .op >> nth=0'); await m.wait_for_timeout(500)
        print([await x.inner_text() for x in await m.query_selector_all('#sc .acts button')])
        await m.screenshot(path='y_sheet.png'); print(await m.inner_text('#ptx'), errs)
        await b.close()
asyncio.run(main())
