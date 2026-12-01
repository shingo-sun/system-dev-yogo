import asyncio
from playwright.async_api import async_playwright
# iPhoneの癖をまねる：cancel直後に、新しく話し始めたものの onend がすぐ届く
MOCK="""window.__said=[];let cur=null,t=null;const U=function(x){this.text=x};window.SpeechSynthesisUtterance=U;
Object.defineProperty(window,'speechSynthesis',{value:{get speaking(){return !!cur},pending:false,paused:false,getVoices:()=>[],resume(){},
 cancel(){window.__cx=Date.now();cur=null;clearTimeout(t)},
 speak(u){window.__said.push(u.text.slice(0,6));cur=u;u.onstart&&u.onstart();
   if(Date.now()-(window.__cx||0)<400) setTimeout(()=>u.onend&&u.onend(),80);   // 偽の終わり
   t=setTimeout(()=>{if(cur===u){cur=null;u.onend&&u.onend()}},2500);}}})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
        m=await c.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.add_init_script(MOCK)
        await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.tap('#autoPlay'); await m.wait_for_timeout(800)
        t1=await m.inner_text('#sc .t'); await m.tap('#sc .nx'); await m.wait_for_timeout(1500); t2=await m.inner_text('#sc .t')
        s=await m.evaluate('window.__said')
        await m.tap('#sc .rels button >> nth=0'); await m.wait_for_timeout(1500); t3=await m.inner_text('#sc .t'); s3=await m.evaluate('window.__said')
        await m.wait_for_timeout(3500); t4=await m.inner_text('#sc .t'); s4=await m.evaluate('window.__said')
        print(t1,'→次へ→',t2,s,'| 関連語→',t3,s3[-1],'| 読み終わり→',t4,s4[-1],errs); await b.close()
asyncio.run(main())
