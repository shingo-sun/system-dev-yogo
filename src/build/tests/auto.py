import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.add_init_script("window.__said=[];const U=function(t){this.text=t};window.SpeechSynthesisUtterance=U;Object.defineProperty(window,'speechSynthesis',{value:{speaking:false,pending:false,paused:false,getVoices:()=>[],cancel(){},resume(){},speak(u){window.__said.push(u.text);u.onstart&&u.onstart();setTimeout(()=>u.onend&&u.onend(),300);}}})")
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.screenshot(path='/tmp/auto0.png')
        await m.tap('#autoPlay'); await m.wait_for_timeout(3500)
        said=await m.evaluate('window.__said'); prog=await m.inner_text('#ptx'); btn=await m.inner_text('#autoPlay')
        await m.screenshot(path='/tmp/auto1.png'); await m.tap('#sc .ast'); await m.wait_for_timeout(1500); n2=len(await m.evaluate('window.__said'))
        print(said, prog, btn, 'after stop', n2, errs); await b.close()
asyncio.run(main())
