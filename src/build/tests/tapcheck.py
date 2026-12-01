import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1400,'height':1000})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/book3/システム開発の用語_目次_v2.html'); await pg.wait_for_timeout(800)
        print(await pg.evaluate('window.__toc'))
        await pg.click('#jump button:has-text("さ")'); await pg.wait_for_timeout(200)
        print('info:',await pg.inner_text('#info'))
        await pg.click('#stage .w[data-i]:has-text("認証")') if await pg.query_selector('#stage .w[data-i]:has-text("認証")') else None
        await pg.click('#jump button:has-text("な")'); await pg.wait_for_timeout(200)
        await pg.click('#stage .w[data-i]:has-text("認証")'); await pg.wait_for_timeout(200)
        print('card:',await pg.inner_text('#card'))
        await pg.screenshot(path='shot2.png')
        m=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
        await m.goto('file:///home/claude/book3/システム開発の用語_目次_v2.html'); await m.wait_for_timeout(800)
        await m.tap('#stage .w[data-i]:has-text("Auth0")'); await m.wait_for_timeout(200)
        print('mobile card:',await m.inner_text('#card'))
        await m.screenshot(path='shot3.png')
        print('errors',errs); await b.close()
asyncio.run(main())
