import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語_目次_v2.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2)
        errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto(F); await m.wait_for_timeout(800)
        await m.screenshot(path='m1.png')
        await m.tap('#ix a:has-text("さ")'); await m.wait_for_timeout(700); await m.screenshot(path='m2.png')
        await m.fill('#q','にんしょう'); await m.wait_for_timeout(200)
        print('hit',await m.inner_text('#hit'))
        await m.fill('#q','deploy'); print('hit deploy',await m.inner_text('#hit'))
        await m.fill('#q','ニンショウ'); print('hit kata',await m.inner_text('#hit'))
        await m.fill('#q',''); await m.tap('#fl button:has-text("セキュリティ")'); await m.wait_for_timeout(300)
        print('field',await m.evaluate("document.querySelectorAll('#m .tm:not([hidden])').length"))
        await m.screenshot(path='m3.png')
        await m.tap('#m .tm:not([hidden]) button >> nth=2'); await m.wait_for_timeout(400); await m.screenshot(path='m4.png')
        await m.tap('#sc .cl'); await m.wait_for_timeout(300)
        await m.tap('#toPaper'); await m.wait_for_timeout(300); print('paper mode stage visible', await m.is_visible('#stage'))
        d=await b.new_page(viewport={'width':1400,'height':1000})
        await d.goto(F); await d.wait_for_timeout(800); print('desktop mobile visible', await d.is_visible('#m'), 'stage', await d.is_visible('#stage'))
        print('errors',errs); await b.close()
asyncio.run(main())
