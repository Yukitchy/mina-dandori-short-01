// ショート欄 5案の共通エンジン。各案は window.PLAN = {n,name, card(S), flow(S)} だけ持つ。
// 本実装でもそのまま使える部分: CLIPS/TPLS の形、状態名(none/making/todo/sched/done)、player()。
const CLIPS=[
 ['radiokaikan-1','RADIO KAIKAN',2.4],['animate-1','ANIMATE',1.8],['gachapon-1','GACHAPON',1.6],['mandarake-1','MANDARAKE',2.2],
 ['shosen-1','SHOSEN',1.9],['jangara-1','JANGARA',2.6],['wakou-1','WAKOU',1.7],['tamagoken-1','TAMAGOKEN',2.0],
 ['athome-1','@HOME CAFE',2.3],['radiokaikan-2','8F',1.5],['wakou-2','WAKOU 2',1.8],['sushiro-1','SUSHIRO',2.1]
].map(([id,en,sec])=>({id,en,sec}));
const TPLS={beat:['ビート切り','0.5秒で切替・白フラッシュ',520],film:['フィルム','黒帯と日付・少し色あせ',1300],
 title:['大見出し','場所の名前を画面いっぱい',900],split:['2分割','上下に2カットずつ',1000],zoom:['ゆっくりズーム','寄りながら溶けて切替',2200]};
const ROOT='../';
const DEF=['radiokaikan-1','gachapon-1','mandarake-1','jangara-1','tamagoken-1','athome-1','wakou-1'];
const S={st:'done',sel:DEF.slice(),tpl:'beat',open:false,step:1,pct:0};
const clip=id=>CLIPS.find(c=>c.id===id);
const len=s=>Math.min(30,s.sel.reduce((a,id)=>a+clip(id).sec,0)*(s.tpl==='zoom'?1.6:1));
const fmt=t=>'0:'+String(Math.round(t)).padStart(2,'0');
const im=id=>`${ROOT}img/${id}.jpg`;
const PILL={none:'未作成',making:'作成中',todo:'投稿待ち',sched:'予約済み 21:00',done:'投稿済み'};
const pill=s=>`<span class="pc-pill ${s.st}">${PILL[s.st]}</span>`;
const sub=s=>s.st==='none'?'ツアーの動画・写真からつなぎます':`${TPLS[s.tpl][0]} ・ ${s.sel.length}カット ・ ${fmt(len(s))}${s.st==='done'?' ・ 12/3 21:00':s.st==='sched'?' ・ 21:00 に投稿予約':''}`;
// 状態ごとのボタン。既存カードと同じ並び(主ボタン→作り直すリンク)
function btns(s,o={}){
 if(s.st==='none')return `<button class="pc-main" data-act="make">${o.make||'作る'}</button>`;
 if(s.st==='making')return `<div class="bar"><i style="width:${s.pct}%"></i></div><span class="pc-sub">書き出し中… ${s.pct}%（閉じても続きます）</span>`;
 const main=s.st==='todo'?`<button class="pc-main" data-act="sched">予約する（21:00）</button>`
  :s.st==='sched'?`<button class="pc-main" data-act="cancel">予約を取り消す</button>`
  :`<a class="pc-main ghost" href="#" data-act="ig">インスタで見る</a>`;
 return main+`<button class="pc-link" data-act="make">作り直す</button>`;
}
const play=(s,cls='')=>`<div class="sp ${cls}" data-play="${s.tpl}|${s.sel.join(',')}"></div>`;
// --- 作る流れの部品 ---
const stepper=s=>`<ol class="steps">${['クリップ','テンプレ','プレビュー','投稿'].map((t,i)=>`<li class="${s.step===i+1?'on':s.step>i+1?'ok':''}" data-step="${i+1}">${t}</li>`).join('')}</ol>`;
const clipGrid=(s,cols)=>`<div class="clips"${cols?` style="grid-template-columns:repeat(${cols},1fr)"`:''}>${CLIPS.map(c=>{const k=s.sel.indexOf(c.id);
 return `<button class="clip${k>=0?' on':''}" data-clip="${c.id}"><img src="${im(c.id)}" alt="${c.en}" loading="lazy"><span class="n">${k>=0?k+1:''}</span><span class="dur">${c.sec.toFixed(1)}s</span></button>`}).join('')}</div>`;
const selStrip=s=>`<div class="strip">${s.sel.map((id,i)=>`<div class="sc"><img src="${im(id)}" alt=""><div class="mv"><button data-mv="${id}|-1" aria-label="前へ">◀</button><button data-mv="${id}|0" aria-label="外す">✕</button><button data-mv="${id}|1" aria-label="後へ">▶</button></div></div>`).join('')}</div>`;
const tplGrid=(s,cols)=>`<div class="tpls"${cols?` style="grid-template-columns:repeat(${cols},1fr)"`:''}>${Object.entries(TPLS).map(([k,[n,d]])=>`<button class="tpl${s.tpl===k?' on':''}" data-tpl="${k}"><div class="sp" data-play="${k}|${s.sel.join(',')}"></div><b>${n}</b><small>${d}</small></button>`).join('')}</div>`;
const postForm=s=>`<textarea aria-label="キャプション">Akihabara, Dec 3. Thank you for joining!</textarea>
 <div class="kv"><span>長さ</span><b>${fmt(len(s))}（${s.sel.length}カット）</b><span>テンプレ</span><b>${TPLS[s.tpl][0]}</b><span>音</span><b>テンプレの曲（仮）</b><span>投稿先</span><b>リール＋フィードにも表示</b></div>
 <div class="btns"><button class="pc-main" data-act="export">書き出して予約（21:00）</button><button class="pc-link" data-act="exportNow">今すぐ投稿</button></div>`;
// --- 再生器 ---
function player(el){
 const [tpl,ids]=el.dataset.play.split('|');const cl=ids.split(',').filter(Boolean).map(clip);
 el.classList.add('sp-'+tpl);el.removeAttribute('data-play');
 if(!cl.length){el.innerHTML='<span style="position:absolute;inset:0;display:grid;place-items:center;font-size:12px;color:#aaa">クリップ未選択</span>';return}
 el.innerHTML=cl.map(c=>`<img src="${im(c.id)}" alt="">`).join('')+`<i class="sp-x"></i><b class="sp-t"></b><span class="sp-d">'26 12 03</span>`;
 const ims=[...el.querySelectorAll('img')],x=el.querySelector('.sp-x'),t=el.querySelector('.sp-t');let i=0;
 const step=()=>{if(!el.isConnected)return clearInterval(iv);
  ims.forEach((m,k)=>{m.classList.toggle('on',k===i);m.classList.toggle('on2',tpl==='split'&&ims.length>1&&k===(i+1)%ims.length)});
  t.textContent=cl[i].en;x.classList.remove('go');void x.offsetWidth;x.classList.add('go');i=(i+(tpl==='split'?2:1))%ims.length};
 step();const iv=setInterval(step,TPLS[tpl][2]);
}
// --- 画面 ---
const FEED=['radiokaikan-2','animate-1','shosen-1','wakou-2'];
function page(){
 return `<div class="dev"><b>ショート案${PLAN.n}　${PLAN.name}</b><span class="g">${Object.keys(PILL).map(k=>`<button data-st="${k}" class="${S.st===k?'on':''}">${PILL[k].replace(' 21:00','')}</button>`).join('')}</span>
 <span class="g"><button data-dev="pc" class="${document.body.classList.contains('phone')?'':'on'}">PC</button><button data-dev="phone" class="${document.body.classList.contains('phone')?'on':''}">スマホ</button></span><span class="fill"></span><a href="../">← 5案の見比べボード</a></div>
 <div class="top">だんどりー <small>ゲスト詳細</small></div>
 <div class="app"><section class="lt"><h1>Emma さん</h1><p>ダミーのゲストです</p>
  <div class="row"><span>ツアー</span>秋葉原アニメツアー</div><div class="row"><span>日時</span>12/3（水）13:00–16:00</div><div class="row"><span>人数</span>2名</div><div class="row"><span>予約元</span>Airbnb</div><div class="row"><span>お礼の連絡</span>送信済</div><div class="row"><span>レビュー依頼</span>送信済</div></section>
 <section class="rt"><h2>インスタ投稿</h2><div class="pc-cards">
  <div class="pc-card"><div class="pc-th"><img src="${im(FEED[0])}" alt="フィード画像"></div><div class="pc-mt"><b>フィード</b><span class="pc-pill done">投稿済み</span><span class="pc-sub">写真8枚 ・ 12/3 21:00</span><a class="pc-main ghost" href="#" data-act="ig">インスタで見る</a><button class="pc-link">作り直す</button></div></div>
  <div class="pc-card"><div class="pc-th"><img class="pc-9x16" src="${im('jangara-1')}" alt="ストーリー画像"></div><div class="pc-mt"><b>ストーリー</b><span class="pc-pill done">投稿済み</span><span class="pc-sub">コラージュ ・ 12/3 21:00</span><button class="pc-link">作り直す</button></div></div>
  ${PLAN.card(S)}</div></section></div>${S.open?PLAN.flow(S):''}`;
}
function R(){const y=scrollY,sh=document.querySelector('[data-keep]'),st=sh&&sh.scrollTop;document.getElementById('app').innerHTML=page();
 document.querySelectorAll('[data-play]').forEach(player);scrollTo(0,y);const n=document.querySelector('[data-keep]');if(n&&st)n.scrollTop=st}
function exportRun(){S.open=false;S.st='making';S.pct=0;R();const iv=setInterval(()=>{S.pct=Math.min(100,S.pct+9);
 if(S.pct>=100){clearInterval(iv);S.st=S.after||'sched'}R()},220)}
const ACT={make:()=>{S.open=true;S.step=S.st==='none'?1:3},close:()=>{S.open=false},sched:()=>{S.st='sched'},cancel:()=>{S.st='todo'},
 ig:()=>alert('（モック）インスタのリールが開きます'),export:()=>{S.after='sched';exportRun();return 1},exportNow:()=>{S.after='done';exportRun();return 1},
 next:()=>{S.step=Math.min(4,S.step+1)},back:()=>{S.step=Math.max(1,S.step-1)}};
document.addEventListener('click',e=>{if(e.target.matches('.pc-sheet')){S.open=false;return R()}const b=e.target.closest('[data-act],[data-clip],[data-tpl],[data-mv],[data-st],[data-step],[data-dev]');if(!b)return;e.preventDefault();const d=b.dataset;
 if(d.act){if((PLAN.act&&PLAN.act[d.act]||ACT[d.act])(b))return}
 else if(d.clip){const k=S.sel.indexOf(d.clip);k<0?S.sel.push(d.clip):S.sel.splice(k,1)}
 else if(d.tpl)S.tpl=d.tpl;
 else if(d.mv){const[id,m]=d.mv.split('|'),k=S.sel.indexOf(id),j=k+ +m;if(m==='0')S.sel.splice(k,1);else if(j>=0&&j<S.sel.length)[S.sel[k],S.sel[j]]=[S.sel[j],S.sel[k]]}
 else if(d.st){S.st=d.st;S.pct=64;S.open=false;S.sel=d.st==='none'?[]:S.sel.length?S.sel:DEF.slice()}
 else if(d.step)S.step=+d.step;
 else if(d.dev)document.body.classList.toggle('phone',d.dev==='phone');
 R()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&S.open){S.open=false;R()}});
addEventListener('DOMContentLoaded',()=>{const q=new URLSearchParams(location.search);if(q.get('st')){S.st=q.get('st');if(S.st==='none')S.sel=[]}if(q.has('flow')){S.open=true;S.step=+q.get('flow')||1}if(q.has('phone'))document.body.classList.add('phone');R()});
