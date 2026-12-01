import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await b.new_page(viewport={'width':1200,'height':900})
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(4000)
        print(await m.evaluate("""()=>{const t=document.querySelector('.dgs text.wt');return t?getComputedStyle(t).fill:null}"""))
        await b.close()
asyncio.run(main())
