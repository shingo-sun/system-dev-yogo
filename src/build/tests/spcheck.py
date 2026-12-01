import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
        errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.add_init_script("""window.__spoken=[];
          const fake={speak:u=>{window.__spoken.push(u.text);}, cancel:()=>{window.__spoken.push('CANCEL')}, getVoices:()=>[{lang:'ja-JP',name:'ja'}], onvoiceschanged:null};
          Object.defineProperty(window,'speechSynthesis',{value:fake,configurable:true});
          Object.defineProperty(window,'SpeechSynthesisUtterance',{value:function(t){this.text=t;},configurable:true});""")
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(2500)
        await m.fill('#q','マイグレーション'); await m.tap('#m .tm:not([hidden]) .op'); await m.wait_for_timeout(400)
        await m.tap('#sc .sp'); await m.wait_for_timeout(200); await m.screenshot(path='sp1.png')
        print(await m.evaluate('window.__spoken'), await m.get_attribute('#sc .sp','aria-label'))
        await m.tap('#sc .sp'); print('after stop', await m.get_attribute('#sc .sp','aria-label'))
        await m.tap('#sc .rels button >> nth=0'); await m.wait_for_timeout(200); await m.tap('#sc .sp')
        await m.fill('#q','') if False else None
        print(await m.evaluate('window.__spoken.slice(-4)'))
        print('errors',errs); await b.close()
asyncio.run(main())
