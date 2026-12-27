import threading,http.server
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),http.server.SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
w=sync_playwright().start()
import sys,shutil
b=w.webkit.launch() if 'webkit' in sys.argv else w.chromium.launch(executable_path=shutil.which('chromium'))
url=f'http://127.0.0.1:{server.server_port}/v2/'
p=b.new_page(**(w.devices["iPhone 15"] if 'webkit' in sys.argv else {}))
p.set_default_timeout(4500)
errors=[]
dialogs=[]
p.on('pageerror',lambda e:errors.append(str(e)))
p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
p.on('dialog',lambda d:(dialogs.append(d.message),d.accept()))
p.goto(url)
e=p.evaluate
L=p.locator
click=p.click
assert e('[active().length,spend(),sum(ret()),sum(fresh())]')==[108,24000,19000,5000]
assert e("""sweep.length===64 && sweep.every(([id,name,school,pos,cost,note])=>{
 const matches=BASE.filter(x=>x.name===name);
 return matches.length===1 && matches[0].id===id && matches[0].cost===cost &&
 !matches[0].active && matches[0].note.includes(note) && group(matches[0])
})""")
e("go('Scouting Board')")
p.fill('#search','Howes')
click('#results .plain')
assert p.input_value('#offer')=='2070'
p.fill('#offer','2501')
click('text=Save offer')
assert e("$('offer').validity.rangeOverflow")
p.fill('#offer','2500')
click('text=Save offer')
assert e("state.players.find(x=>x.id==='ot-howes').cost===2500")
p.fill('#search','Mississippi State')
for name in ['Jett Jefferson','Kyle Johnson','Jameer Grimsley']:
 assert L('tbody tr').filter(has_text=name).count()==1
click('button:has-text("Jett Jefferson")')
assert 'Jan 19' in L('dialog').inner_text() and '200 lb' in L('dialog').inner_text()
click('dialog button:has-text("Close")')
p.fill('#search','Desir')
assert L('tbody tr').count()==2
p.fill('#search','Sagapolutele')
click('#results .plain')
assert '3 yrs left' in L('dialog').inner_text()
click('dialog button:has-text("Add at current offer")')
assert e('spend()')==27500
p.reload()
assert e('spend()')==27500
e("let oldSave=defaults('dec24');oldSave.players[0].cost=555;localStorage.setItem('westwood-gm-v2',JSON.stringify(oldSave))")
p.reload()
assert e("edition==='howes'&&spend()===24005&&state.players.length===211")
e("localStorage.setItem('westwood-gm-v2',JSON.stringify(defaults('dec27')))")
p.reload()
assert e("state.players.length===211&&spend()===24000")
e("localStorage.clear()")
p.reload()
for width in [320,375,393,667,734,768,852,932,1024,1440]:
 p.set_viewport_size(dict(width=width,height=393 if 667<=width<=932 else 852))
 assert e("""Array.from($('nav').children,b=>b.textContent).every(t=>{
   go(t);
   const fields=[...document.querySelectorAll('input,select')];
   return document.documentElement.scrollWidth<=innerWidth &&
    [...document.querySelectorAll('#strip small,#strip b,#strip button')].every(el=>getComputedStyle(el).whiteSpace==='nowrap') &&
    (innerWidth>932||fields.every(el=>parseFloat(getComputedStyle(el).fontSize)>=16))
 })"""),width
print('mobile layouts passed',flush=True)
p.set_viewport_size(dict(width=390 if 'webkit' in sys.argv else 1440,height=844))
e("go('Dashboard')")
cap='input[type=number]'
p.fill(cap,'10000')
p.press(cap,'Tab')
assert '-14.00M' in L('#strip').inner_text()
p.fill(cap,'1e50')
p.press(cap,'Tab')
assert e('state.cap')==10000
click('text=Load recommended')
assert e("projectedSlots().LT.p.name==='Connor Howes'&&!active().some(x=>x.name==='David Sanders Jr.')")
assert e('[active().length,spend()]')==[127,47990]
p.reload()
assert e('spend()')==47990
with p.expect_download() as d: click('text=Export')
file=d.value.path()
click('text=Reset to current')
assert e('spend()')==24000
L('input[type=file]').set_input_files(file)
p.wait_for_function('spend()===47990')
click('nav >> text=Roster Builder')
L('[aria-label=Position]').select_option('QB')
L('[aria-label="Roster status"]').select_option('active')
assert L('tbody tr').count()==e("active().filter(p=>p.pos==='QB').length")
click('button.sort:has-text("Offer")')
assert e("Array.from(document.querySelectorAll('tbody .action'),b=>state.players.find(x=>b.ariaLabel==='Release '+x.name).cost).every((n,i,a)=>!i||n>=a[i-1])")
assert e('sortDirection===1&&sortKey==="cost"')
p.fill('#search','NiCo')
click('#results .plain')
assert e("getComputedStyle($('offer')).fontSize==='16px' || innerWidth>932")
old=e("active().find(p=>p.name.startsWith('Nico')).cost")
p.fill('#offer','1')
click('text=Save offer')
assert e('spend()')==47991-old and '$1K' in L('#results').inner_text()
click('.action')
assert e("money(1)==='$0.001M' && !active().some(p=>p.name==='Nico Iamaleava')")
assert e('spend()')==47990-old
L('[aria-label="Roster status"]').select_option('inactive')
click('.action')
assert e('spend()')==47991-old
click('text=Clear filters')
assert L('tbody tr').count()==211
click('nav >> text=Depth Chart')
dt=e('projectedSlots().DT1.p.id')
L('[aria-label="Starter DT2"]').select_option(dt)
assert e("""()=>{let s=projectedSlots(),ids=Object.values(s).map(x=>x.p.id),used=new Set(ids);
return used.size===22&&s.DT2.p.id===state.depth.DT2&&rotation('DT1',used).length===2}""")
print('finance, import, board, depth passed',flush=True)
for i in range(2):
 click('nav >> text=Scouting Board')
 click('text=Add a player')
 p.fill('[name=player]','QA Test')
 p.fill('[name=school]','Example')
 L('[name=pos]').select_option('DT')
 p.fill('[name=cost]','450')
 p.fill('[name=source]','http://example.org')
 click('#leadForm button')
 assert L('#leadError').inner_text()
 p.fill('[name=source]','https://example.org')
 click('#leadForm button')
 assert e('state.players.length===212')
 click('text=Share or suggest')
 assert 'issues/new' in L('dialog a').get_attribute('href')
 click('dialog button:has-text("Close")')
e("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async v=>window.link=v}})")
click('#results .plain')
click('text=Share or suggest')
click('#copyLead')
lead=e('window.link')
q=b.new_page()
q.goto(lead)
assert q.input_value('[name=player]')=='QA Test' and q.evaluate('state.players.length')==211
q.close()
click('dialog button:has-text("Close")')
click('header .primary')
for kind in ['depth chart','full roster']:
 with p.expect_download(timeout=12000) as d: click('dialog button:has-text("Download '+kind+'")')
 data=d.value.path().read_bytes()
 assert data.startswith(b'\x89PNG') and len(data)>10000
 print(kind,len(data),flush=True)
e("Object.defineProperty(navigator,'clipboard',{value:{writeText:async v=>window.link=v}})")
click('text=Copy roster link')
link=e('window.link')
# Exercise the Web Share file handoff without sending anything externally.
e("""Object.defineProperties(navigator,{
 canShare:{value:({files})=>files[0] instanceof File&&files[0].type==='image/png'},
 share:{value:async({files})=>{window.sharedPNG=files[0];throw new DOMException('Canceled','AbortError')}}
})""")
for kind in ['depth chart','full roster']:
 e("window.sharedPNG=null")
 click('dialog button:has-text("Download '+kind+'")')
 p.wait_for_function("window.sharedPNG && document.querySelector('#shareStatus img').naturalWidth>0")
 assert e("sharedPNG.size>10000 && sharedPNG.name.endsWith('.png') && document.querySelector('#shareStatus img').src.startsWith('blob:')")
 e("window.sharedPNG=null")
 click('#shareStatus button')
 assert e('!!window.sharedPNG')
print('file sharing, cancel and retry passed')
expected=e('JSON.stringify(state.players)')
html=open('v2/index.html').read().replace("const CURRENT='howes'","const CURRENT='future'").replace('let edition=CURRENT','editions.future=editions.howes.slice(1).reverse();let edition=CURRENT')
q=b.new_page()
q.route('**/*',lambda r:r.fulfill(content_type='text/html',body=html))
q.goto(link)
assert q.evaluate('JSON.stringify(state.players)')==expected and q.evaluate('state.depth.DT2')==dt
assert q.evaluate("BASE.length===211&&editions.future.length===210")
q.goto(url+'#v2=WzQ5MDAwLFtdLHt9XQ==')
assert q.evaluate('[spend(),BASE.length]')==[24000,147]
assert e("""()=>{const before=state;for(const change of [x=>x.cap=-1,x=>x.players.find(p=>p.id==='ot-howes').cost=2501,x=>x.players[0].cost=1e20,x=>x.players[1].id=x.players[0].id,x=>x.version='unknown',x=>x.players.at(-1).name='<invalid>',x=>x.players.at(-1).source='http://example.org']){
let x=JSON.parse(JSON.stringify(state));change(x);try{restore(x);return false}catch{}}
return state===before}""")
e("Storage.prototype.setItem=()=>{throw Error()};toggle('r0')")
assert 'Export' in L('#notice').inner_text()
print(dialogs,errors)
assert not errors
b.close()
w.stop()
