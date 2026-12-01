import sys,asyncio
from playwright.async_api import async_playwright
async def main(src,out,png):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1400,'height':1000})
        await pg.goto('file://'+src); await pg.wait_for_timeout(800)
        print(await pg.evaluate('window.__toc'))
        await pg.screenshot(path=png)
        await pg.pdf(path=out,prefer_css_page_size=True,print_background=True)
        await b.close()
asyncio.run(main(*sys.argv[1:]))
