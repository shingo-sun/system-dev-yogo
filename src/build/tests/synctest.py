import asyncio, json
from playwright.async_api import async_playwright
F='file:///home/claude/book3/システム開発の用語.html'
MOCK=r"""
window.__store = %s;
window.claude = { use: async (name) => {
  await new Promise(r=>setTimeout(r,50));
  if (name==='user') return { id: async()=> 'u123' };
  if (name==='db') return { collection: (p)=>({ doc:(k)=>({
      get: async()=> { const v = window.__store[p+'/'+k]; return { exists: !!v, data: ()=> v ? JSON.parse(JSON.stringify(v)) : undefined }; },
      set: async(obj)=> { window.__store[p+'/'+k] = JSON.parse(JSON.stringify(obj)); window.__writes=(window.__writes||0)+1; } }) }) };
  return null; } };
"""
async def page(b, store, local=None):
    ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    m=await ctx.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
    await m.add_init_script(MOCK % json.dumps(store))
    if local is not None:
        await m.add_init_script("if(!sessionStorage.getItem('seeded')){localStorage.clear();" + "".join(f"localStorage.setItem({json.dumps(k)},{json.dumps(v)});" for k,v in local.items()) + "sessionStorage.setItem('seeded','1')}")
    await m.goto(F); await m.wait_for_timeout(3000)
    return ctx,m,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        # 1) 古い版：端末に記録あり、サーバー空 → サーバーへ送る
        ctx,m,errs=await page(b,{},{'sdg-level-v1':json.dumps({'ACID':2,'AI':1}),'sdg-updated':'1000'})
        print('A progress', await m.inner_text('#ptx'))
        store=await m.evaluate('window.__store'); print('A store levels', list(store.values())[0]['level'] if store else None, 'errors', errs)
        await ctx.close()
        # 2) 新しい版：端末は空、サーバーに記録あり → 取り込む
        ctx,m,errs=await page(b,store,{})
        print('B progress', await m.inner_text('#ptx'))
        await m.tap('#m .tm[data-id] .lvp >> nth=0'); await m.wait_for_timeout(1800)   # A/Bテスト 0->1
        store2=await m.evaluate('window.__store'); print('B store levels', list(store2.values())[0]['level'], 'writes', await m.evaluate('window.__writes'), 'errors', errs)
        await m.tap('#mh .bkopen'); await m.wait_for_timeout(200); print('dialog:', (await m.inner_text('.bks'))[:60])
        await ctx.close()
        # 3) ファイルとして開く（claudeなし）
        ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); m=await ctx.new_page(); errs=[]; m.on('pageerror',lambda e:errs.append(str(e)))
        await m.goto(F); await m.wait_for_timeout(2500); await m.tap('#m .tm[data-id] .lvp >> nth=0'); await m.wait_for_timeout(300)
        await m.tap('#mh .bkopen'); print('file mode dialog:', (await m.inner_text('.bks'))[:50], 'errors', errs)
        await b.close()
asyncio.run(main())
