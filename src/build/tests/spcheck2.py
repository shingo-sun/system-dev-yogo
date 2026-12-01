import asyncio
from playwright.async_api import async_playwright
MOCK={'ok':"""window.__spoken=[];const fake={speaking:false,pending:false,paused:false,
  speak(u){window.__spoken.push(u.text);this.speaking=true;setTimeout(()=>{u.onstart&&u.onstart();},50);setTimeout(()=>{this.speaking=false;u.onend&&u.onend();},400);},
  cancel(){window.__spoken.push('CANCEL');this.speaking=false;}, resume(){}, getVoices:()=>[{lang:'ja-JP'}], onvoiceschanged:null};
  Object.defineProperty(window,'speechSynthesis',{value:fake,configurable:true});
  Object.defineProperty(window,'SpeechSynthesisUtterance',{value:function(t){this.text=t;},configurable:true});""",
 'silent':"""window.__spoken=[];const fake={speaking:false,pending:false,paused:false,speak(u){window.__spoken.push(u.text);},cancel(){window.__spoken.push('CANCEL');},resume(){},getVoices:()=>[],onvoiceschanged:null};
  Object.defineProperty(window,'speechSynthesis',{value:fake,configurable:true});
  Object.defineProperty(window,'SpeechSynthesisUtterance',{value:function(t){this.text=t;},configurable:true});"""}
async def run(b,kind):
    m=await b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2)
    errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
    await m.add_init_script(MOCK[kind])
    await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(2500)
    await m.fill('#q','リポジトリ'); await m.tap('#m .tm:not([hidden]) .op'); await m.wait_for_timeout(400)
    await m.tap('#sc .sp'); await m.wait_for_timeout(3000)
    print(kind, await m.evaluate('window.__spoken'), 'help:', await m.query_selector('#sc .sph') is not None, 'errors',errs)
    if kind=='silent': await m.screenshot(path='sp2.png')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        await run(b,'ok'); await run(b,'silent'); await b.close()
asyncio.run(main())
