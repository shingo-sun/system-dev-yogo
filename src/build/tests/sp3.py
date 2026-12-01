import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.add_init_script("const U=function(t){this.text=t};window.SpeechSynthesisUtterance=U;Object.defineProperty(window,'speechSynthesis',{value:{speaking:false,pending:false,paused:false,getVoices:()=>[],cancel(){},resume(){},speak(u){window.__rate=u.rate;u.onstart&&u.onstart();}}})")
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#m .tm[data-id] .op >> nth=0'); await m.wait_for_timeout(300)
        before=await m.inner_text('#sc .lvb'); await m.tap('#sc .sp'); await m.wait_for_timeout(300); after=await m.inner_text('#sc .lvb')
        await m.screenshot(path='/tmp/sp3.png'); print(await m.evaluate('window.__rate'),before,'->',after, await m.inner_text('#ptx'), errs); await b.close()
asyncio.run(main())
