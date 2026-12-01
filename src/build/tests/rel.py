import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        # 本物に近い動き：cancel すると、読み上げ中のものに少し遅れて onend が届く
        await m.add_init_script("""window.__said=[];let cur=null;const U=function(t){this.text=t};window.SpeechSynthesisUtterance=U;
        Object.defineProperty(window,'speechSynthesis',{value:{get speaking(){return !!cur},pending:false,paused:false,getVoices:()=>[],resume(){},
          cancel(){const u=cur;cur=null;if(u)setTimeout(()=>u.onend&&u.onend(),50)},
          speak(u){window.__said.push(u.text.slice(0,6));cur=u;u.onstart&&u.onstart();setTimeout(()=>{if(cur===u){cur=null;u.onend&&u.onend()}},2000);}}})""")
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#autoPlay'); await m.wait_for_timeout(500)
        t1=await m.inner_text('#sc .t'); await m.tap('#sc .rels button >> nth=0'); await m.wait_for_timeout(1000); t2=await m.inner_text('#sc .t')
        await m.wait_for_timeout(2600); t3=await m.inner_text('#sc .t')
        print(t1,'->',t2,'(1.5s後)',t3, await m.evaluate('window.__said'), errs); await b.close()
asyncio.run(main())
