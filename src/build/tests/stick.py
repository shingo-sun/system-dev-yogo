import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        m=await c.new_page()
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#m .tm[data-id] .op >> nth=3'); await m.wait_for_timeout(500)
        r=await m.evaluate("()=>{const a=document.querySelector('#sc .nx').getBoundingClientRect();return [a.top,a.bottom,innerHeight]}")
        print(r); await m.screenshot(path='/tmp/stick.png'); await b.close()
asyncio.run(main())
