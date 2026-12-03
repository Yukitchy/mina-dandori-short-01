// 5案を実ブラウザで押して流れを確かめ、PC/スマホ/作る画面を撮る。python3 -m http.server 8793 で配信中に node tools/check.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U='http://localhost:8793/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const n of [1,2,3,4,5]){const p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U+n+'/?st=none');await p.waitForTimeout(500);
 if(n===5){await p.click('[data-act=pick] >> nth=1');ok(await p.locator('.rt .pc-pill').last().textContent()==='投稿待ち','案5 1本選ぶ→投稿待ち');await p.click('[data-act=make]');}
 else{await p.click('[data-act=make]');for(const i of [0,2,3,5,7])await p.click(`[data-clip] >> nth=${i}`);}
 await p.waitForTimeout(200);const k=await p.$$eval('.clip.on',e=>e.length);ok(k>=5,`案${n} クリップ選択 ${k}`);
 if(n!==2&&n!==4){await p.click('[data-act=next]:visible');}
 await p.click('[data-tpl=film]:visible >> nth=0');await p.waitForTimeout(900);const fl=n===4?null:await p.$(n===3?'.c3':'.pc-sheet>div');if(fl)await p.evaluate(e=>e.scrollTop=0,fl);await (fl?fl.screenshot({path:`shots/${n}-flow.png`}):p.screenshot({path:`shots/${n}-flow.png`}));
 if(n!==2&&n!==4){await p.click('[data-act=next]:visible');await p.waitForTimeout(400);await p.click('[data-act=next]:visible');}
 await p.click('[data-act=export]');await p.waitForTimeout(3200);ok((await p.locator('.rt .pc-pill').last().textContent())==='予約済み 21:00',`案${n} 書き出し→予約済み`);
 ok(!errs.length,`案${n} JSエラーなし ${errs.join('|')}`);
 await p.setViewportSize({width:1440,height:1300});await p.goto(U+n+'/?st='+(n===5?'none':'done'));await p.waitForTimeout(1100);const a=await p.locator('.pc-cards>div').nth(1).boundingBox(),z=await p.locator('.pc-cards>div').nth(2).boundingBox();await p.screenshot({path:`shots/${n}-pc.png`,clip:{x:a.x-12,y:a.y+a.height*0.55,width:a.width+24,height:z.y+z.height-a.y-a.height*0.55+12}});await p.close();
 const m=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});await m.goto(U+n+'/?phone&st=todo');await m.waitForTimeout(800);
 const ov=await m.evaluate(()=>document.documentElement.scrollWidth>innerWidth);ok(!ov,`案${n} スマホ横はみ出しなし`);
 await m.evaluate(()=>document.querySelector('.rt .pc-cards').lastElementChild.scrollIntoView({block:'end'}));await m.waitForTimeout(300);await m.screenshot({path:`shots/${n}-sp.png`});await m.close();}
await b.close();process.exit(bad?1:0)})();
