import asyncio, json
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2,accept_downloads=True)
        m=await ctx.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto(F); await m.wait_for_timeout(500)
        await m.evaluate("localStorage.clear(); localStorage.setItem('sdg-read-v1', JSON.stringify(['ACID','AI','API']))")
        await m.reload(); await m.wait_for_timeout(2500)
        print('migrated:', await m.inner_text('#ptx'))
        await m.tap('#m .tm[data-id] .lvp >> nth=0'); await m.wait_for_timeout(100)   # A/Bテスト 0->1
        await m.tap('#m .tm[data-id] .lvp >> nth=1'); await m.wait_for_timeout(100)   # ACID 1->2
        print('after taps:', await m.inner_text('#ptx'), '|', await m.inner_text('#m .tm[data-id] .lvp >> nth=1'))
        await m.screenshot(path='lv_list.png')
        await m.tap('#fl button[data-f=lv1]'); await m.wait_for_timeout(200); print('filter 読んだだけ:', await m.inner_text('#hit'))
        await m.tap('#fl button[data-f=lv2]'); await m.wait_for_timeout(200); print('filter 説明できる:', await m.inner_text('#hit'))
        await m.tap('#fl button[data-f=all]'); await m.wait_for_timeout(200)
        await m.tap('#m .tm[data-id] .op >> nth=2'); await m.wait_for_timeout(300)
        print('sheet btn:', await m.inner_text('#sc .lvb')); await m.tap('#sc .lvb'); await m.wait_for_timeout(100)
        print('sheet btn after:', await m.inner_text('#sc .lvb'), 'open:', await m.evaluate("document.getElementById('sheet').classList.contains('on')"))
        await m.screenshot(path='lv_sheet.png'); await m.tap('#sc .cl'); await m.wait_for_timeout(300)
        await m.tap('#mtabs button[data-v=card]'); await m.wait_for_timeout(300)
        print('deck:', await m.inner_text('#dcnt'), 'search hidden:', not await m.is_visible('#q'))
        await m.tap('.card .reveal'); await m.wait_for_timeout(100); await m.screenshot(path='lv_card.png')
        await m.tap('.card .ok'); await m.wait_for_timeout(200); print('after ok:', await m.inner_text('#ptx'))
        await m.tap('#mtabs button[data-v=cmp]'); await m.wait_for_timeout(300)
        await m.tap('#pairs [data-pi="0"]'); await m.wait_for_timeout(200); print('after pair:', await m.inner_text('#ptx'))
        await m.screenshot(path='lv_cmp.png')
        await m.tap('#pairs .side >> nth=1'); await m.wait_for_timeout(300); print('pair opens sheet:', await m.inner_text('#sc .t')); await m.tap('#sc .cl'); await m.wait_for_timeout(300)
        await m.tap('#mtabs button[data-v=list]'); await m.wait_for_timeout(200); print('search visible again:', await m.is_visible('#q'))
        # バックアップ
        await m.tap('#mh .bkopen')
        async with m.expect_download() as dl: await m.tap('#bkSave')
        d=await dl.value; await d.save_as('/tmp/lv.json'); data=json.load(open('/tmp/lv.json')); print('export version', data['version'], 'level', data['level'])
        await m.tap('#bkClose'); await m.evaluate("localStorage.removeItem('sdg-level-v1');localStorage.removeItem('sdg-read-v1')"); await m.reload(); await m.wait_for_timeout(2500)
        print('cleared:', await m.inner_text('#ptx'))
        await m.tap('#mh .bkopen'); await m.set_input_files('#bkFile','/tmp/lv.json'); await m.wait_for_timeout(300); print('import:', await m.inner_text('#ptx'))
        await m.tap('#bkClose')
        # 紙面
        await m.tap('#toPaper'); await m.wait_for_timeout(500)
        on=await m.evaluate("[...document.querySelectorAll('#stage [data-ck].on')].length"); print('paper checks visible on first spread:', on)
        print('errors', errs); await b.close()
asyncio.run(main())
