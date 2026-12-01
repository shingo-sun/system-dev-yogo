import asyncio
from playwright.async_api import async_playwright
# 合図が何も来ない（speakingも常にfalse、onstart/onendなし）場合でも進むか
MOCK="window.__said=[];const U=function(x){this.text=x};window.SpeechSynthesisUtterance=U;Object.defineProperty(window,'speechSynthesis',{value:{speaking:false,pending:false,paused:false,getVoices:()=>[],resume(){},cancel(){},speak(u){window.__said.push(u.text.length)}}})"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        m=await (await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)).new_page()
        await m.add_init_script(MOCK); await m.goto('file:///home/claude/book3/システム開発の用語.html'); await m.wait_for_timeout(3000)
        await m.evaluate("()=>{}")
        await m.tap('#autoPlay'); await m.wait_for_timeout(500); a=await m.inner_text('#sc .t'); n=await m.evaluate('window.__said[0]')
        await m.wait_for_timeout(int(n*140/1.2+3500)); print(a,'->',await m.inner_text('#sc .t'), 'help shown:', await m.locator('#sc .sph').count())
        await b.close()
asyncio.run(main())
