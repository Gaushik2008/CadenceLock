from playwright.sync_api import sync_playwright
from pathlib import Path
import time, json
import os
base=os.environ.get('BASE_URL','http://127.0.0.1:8000/')
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 for name in ['CadenceLock']:
  c=b.new_context(viewport={'width':1280,'height':800});page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  page.goto(base);print(name, 'loaded',flush=True)
  if True:
   f=page.locator('#phrase')
   for i in range(3):
    f.focus();f.press_sequentially('abcde',delay=45);f.press('Backspace');f.press('Backspace');f.press('Shift+D');assert f.input_value()=='abcD';page.locator('#submit').click();page.locator('#submit').wait_for(state='visible');page.wait_for_function("!document.querySelector('#submit').disabled")
   assert 'complete' in page.locator('#status').inner_text().lower()
   page.reload();assert 'Verify' in page.locator('#heading').inner_text()
   page.locator('#mode').select_option('normalized')
   f.focus();f.press_sequentially('abcD',delay=45);page.locator('#tolerance').evaluate("(e)=>{e.value=100;e.dispatchEvent(new Event('input'))}");page.locator('#submit').click();page.wait_for_function("!document.querySelector('#submit').disabled");assert 'similarity' in page.locator('#status').inner_text();assert 'normalized' in page.locator('#breakdown').inner_text()
   for _ in range(6):
    f.focus();f.press_sequentially('wrong');assert page.locator('#status').inner_text()=='';page.locator('#submit').click();page.wait_for_function("!document.querySelector('#submit').disabled");assert 'phrase mismatch' in page.locator('#status').inner_text()
   assert page.locator('#history .history-row').count()==5
   page.reload();assert page.locator('#history .history-row').count()==5;assert all('Denied' in s for s in page.locator('.history-row').all_text_contents())
   page.locator('#demo-match').click();page.wait_for_timeout(200);page.screenshot(path='screenshot.jpg',type='jpeg',quality=88,full_page=True);f.focus();f.press('Control+a');f.press('Backspace');assert f.input_value()=='';f.evaluate("(e)=>e.dispatchEvent(new ClipboardEvent('paste',{cancelable:true,bubbles:true}))");assert f.input_value()==''
  assert not errors,errors
  page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(200);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),name+' horizontal overflow'
  # Validate rendered controls at the phone breakpoint; intentionally tiny pixel
  # cells and color swatches are excluded from the general target-size contract.
  assert page.evaluate('''() => [...document.querySelectorAll('button:not(#grid button):not(#palette button), select')].filter(e=>e.getClientRects().length && getComputedStyle(e).visibility!=='hidden').every(e=>{const r=e.getBoundingClientRect();return r.width>0 && r.height>=38 && r.left>=-1 && r.right<=innerWidth+1})'''), 'Mobile controls clipped or too small'
  page.screenshot(path='screenshot-mobile.jpg',type='jpeg',quality=88,full_page=True)
  for width,height in [(320,700),(768,1024),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':width,'height':height});page.wait_for_timeout(80);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),name+' overflow at '+str(width)
  f.focus();page.keyboard.insert_text('a');page.keyboard.insert_text('b');assert f.input_value()=='ab';page.locator('#clear').click()
  assert not errors,errors
  print(name,'browser smoke PASS',flush=True);c.close()
 b.close()
