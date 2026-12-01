import asyncio, json
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,accept_downloads=True)
        m=await ctx.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto(F); await m.wait_for_timeout(2500)
        for i in (0,2,5): await m.tap(f'#m .tm[data-id] .ck >> nth={i}')
        await m.tap('#mh .bkopen'); await m.wait_for_timeout(200); await m.screenshot(path='bk1.png')
        async with m.expect_download() as dl: await m.tap('#bkSave')
        d=await dl.value; path='/tmp/exp.json'; await d.save_as(path); print('download', d.suggested_filename, open(path).read()[:120])
        print(await m.inner_text('#bkMsg'))
        await m.tap('#bkCopy'); await m.wait_for_timeout(200); print('copy:', await m.inner_text('#bkMsg'))
        # clear storage & reload, then import via file (replace)
        await m.evaluate("localStorage.removeItem('sdg-read-v1')"); await m.reload(); await m.wait_for_timeout(2500)
        print('after clear', await m.inner_text('#ptx'))
        await m.tap('#mh .bkopen'); await m.set_input_files('#bkFile', path); await m.wait_for_timeout(300)
        print('import file:', await m.inner_text('#bkMsg')); print(await m.inner_text('#ptx'))
        # paste import merge with an unknown term
        await m.fill('#bkText', json.dumps({"book":"sekaiichi-sysdev-yogo","read":["Git","存在しない語"]})); await m.tap('#bkLoad'); await m.wait_for_timeout(200)
        print('paste:', await m.inner_text('#bkMsg'))
        await m.fill('#bkText','あいう'); await m.tap('#bkLoad'); print('bad:', await m.inner_text('#bkMsg'))
        # desktop button
        dp=await ctx.new_page(); await dp.set_viewport_size({'width':1400,'height':1000}); await dp.goto(F); await dp.wait_for_timeout(2500)
        await dp.evaluate("localStorage.setItem('sdg-view','p')"); await dp.reload(); await dp.wait_for_timeout(2500)
        await dp.click('#bar .bkopen'); await dp.wait_for_timeout(200); print('desktop dialog visible', await dp.is_visible('#bk .bkd')); await dp.screenshot(path='bk2.png')
        print('errors', errs); await b.close()
asyncio.run(main())
