import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.add_init_script("window.__said=[];const U=function(t){this.text=t};window.SpeechSynthesisUtterance=U;Object.defineProperty(window,'speechSynthesis',{value:{speaking:false,pending:false,paused:false,getVoices:()=>[],cancel(){},resume(){},speak(u){window.__said.push(u.text.slice(0,8));u.onstart&&u.onstart();setTimeout(()=>u.onend&&u.onend(),300);}}})")
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#m .tm[data-id] .op >> nth=5'); await m.wait_for_timeout(400)
        chip=await m.inner_text('#sc .ast'); t=await m.inner_text('#sc .t')
        await m.screenshot(path='/tmp/chip.png')
        await m.tap('#sc .ast'); await m.wait_for_timeout(1300)
        print(t, chip, await m.evaluate('window.__said'), await m.inner_text('#sc .ast'), errs); await b.close()
asyncio.run(main())
