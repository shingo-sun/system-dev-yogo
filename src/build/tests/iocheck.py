import asyncio
from playwright.async_api import async_playwright
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148'
async def run(b,f,label):
    ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,user_agent=UA)
    m=await ctx.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
    await m.add_init_script("""window.__played=[];const P=HTMLMediaElement.prototype;P.play=function(){window.__played.push(this.src.slice(0,40));const a=this;setTimeout(()=>a.onended&&a.onended(),300);return Promise.resolve();};""")
    await m.goto('file:///home/claude/book3/'+f); await m.wait_for_timeout(3000)
    await m.fill('#q','Snowflake'); await m.tap('#m .tm:not([hidden]) .op'); await m.wait_for_timeout(300)
    await m.tap('#sc .sp'); await m.wait_for_timeout(100)
    on=await m.get_attribute('#sc .sp','class'); await m.wait_for_timeout(600)
    print(label, await m.evaluate('window.__played'), 'during:',on, 'after:', await m.get_attribute('#sc .sp','class'), 'errors', errs)
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        await run(b,'システム開発の用語_iPhone音声つき.html','embedded')
        await run(b,'システム開発の用語.html','plain-file')
        await b.close()
asyncio.run(main())
