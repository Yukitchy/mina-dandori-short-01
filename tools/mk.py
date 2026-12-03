# 5案の index.html を書き出す。python3 tools/mk.py（各案は CSS と PLAN だけ持つ）
import os
os.chdir(os.path.dirname(__file__) + '/..')
HEAD = '''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>ショート案{n} {name} | だんどりー</title><link rel="icon" href="../favicon.svg">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,700..900&family=Noto+Sans+JP:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../base.css"><style>{css}</style></head><body><div id="app"></div><script src="../short.js"></script><script>
{pre}PLAN={{n:{n},name:"{name}",{js}}};
</script></body></html>'''

P = {}
# ---------- 1 いつものカード＋下から出るシート（4手順） ----------
P[1] = ('いつものカードのまま', '''
.sheet4 .sp.big{width:220px;margin:0 auto}
.nav{display:flex;gap:14px;align-items:center;margin-top:14px}.nav .pc-main{flex:1;margin:0}
@media(max-width:600px){.tpls{grid-template-columns:repeat(3,1fr)!important}}
''', r'''
card:s=>`<div class="pc-card${s.st==='done'?'':' todo'}"><div class="pc-th">${s.st==='none'?'<div class="pc-empty pc-9x16">まだ<br>ありません</div>':play(s)+`<span class="dur">${fmt(len(s))}</span>`}</div>
 <div class="pc-mt"><b>ショート</b>${pill(s)}<span class="pc-sub">${sub(s)}</span>${btns(s)}</div></div>`,
flow:s=>{const body=[
 ()=>`<p class="lead">使うカットを押した順につなぎます。順番は下の◀▶で入れ替えます。</p>${clipGrid(s)}<p class="lead" style="margin:12px 0 4px">つなぐ順（${s.sel.length}カット・${fmt(len(s))}）</p>${selStrip(s)}`,
 ()=>`<p class="lead">見た目のテンプレートを1つ選びます（仮の5種）。</p>${tplGrid(s,3)}`,
 ()=>`${play(s,'big')}<p class="lead" style="text-align:center;margin-top:10px">${TPLS[s.tpl][0]} ・ ${s.sel.length}カット ・ ${fmt(len(s))}</p>`,
 ()=>postForm(s)][s.step-1]();
 const nx=['テンプレを選ぶ','プレビューを見る','投稿の設定へ'][s.step-1];
 return `<div class="pc-sheet on sheet4"><div data-keep><div class="pc-sh-h"><b>${S.st==='none'?'ショートを作る':'ショートを作り直す'}</b><button class="x" data-act="close" aria-label="閉じる">×</button></div>
 ${stepper(s)}${body}${s.step<4?`<div class="nav">${s.step>1?'<button class="pc-link" data-act="back">戻る</button>':''}<button class="pc-main" data-act="next"${s.sel.length?'':' disabled'}>次へ：${nx}</button></div>`:''}</div></div>`}
''')

# ---------- 2 使ったカットが帯で見える＋1画面の編集台 ----------
P[2] = ('カットの帯つき', '''
.c2{grid-template-columns:96px 1fr}.c2 .film{grid-column:1/-1;border-top:1px solid var(--line);padding-top:10px}
.film .lab{display:flex;justify-content:space-between;font-size:11.5px;color:var(--sub);margin-bottom:6px}
.tl{display:flex;gap:2px;height:56px;border-radius:6px;overflow:hidden}
.tl div{position:relative;min-width:0;background:#222 center/cover}.tl span{position:absolute;left:3px;bottom:2px;font:700 10px/1 ui-monospace,monospace;color:#fff;text-shadow:0 0 3px #000}
.wide>div{max-width:920px}
.desk{display:grid;grid-template-columns:200px 1fr;gap:18px}
.desk .tlist{display:grid;gap:6px;align-content:start}
.desk .tlist button{display:flex;justify-content:space-between;align-items:center;border:2px solid var(--line);border-radius:10px;background:#fff;padding:9px 12px;cursor:pointer;font-weight:700;font-size:14px}
.desk .tlist button.on{border-color:#141414}.desk .tlist small{color:var(--sub);font-weight:500;font-size:11.5px}
.sec{font-size:12px;font-weight:800;color:var(--sub);margin:16px 0 6px;letter-spacing:.04em}
.foot{position:sticky;bottom:-26px;background:#fff;border-top:1px solid var(--line);margin:16px -18px -26px;padding:12px 18px 18px;display:flex;gap:14px;align-items:center}
.foot .pc-main{flex:0 0 260px;margin:0}.foot .pc-sub{flex:1}
@media(max-width:700px){.desk{grid-template-columns:1fr}.desk>.sp{width:180px;margin:0 auto}.foot{flex-wrap:wrap}.foot .pc-main{flex:1 1 100%}}
''', r'''
card:s=>{const tot=len(s);return `<div class="pc-card c2${s.st==='done'?'':' todo'}"><div class="pc-th">${s.st==='none'?'<div class="pc-empty pc-9x16">まだ<br>ありません</div>':play(s)+`<span class="dur">${fmt(tot)}</span>`}</div>
 <div class="pc-mt"><b>ショート</b>${pill(s)}<span class="pc-sub">${sub(s)}</span>${btns(s)}</div>
 ${s.sel.length?`<div class="film"><div class="lab"><span>つないだ順</span><span>${fmt(tot)}</span></div><div class="tl">${s.sel.map(id=>`<div style="flex:${clip(id).sec};background-image:url(${im(id)})"><span>${clip(id).sec.toFixed(1)}</span></div>`).join('')}</div></div>`:''}</div>`},
flow:s=>`<div class="pc-sheet on wide"><div data-keep><div class="pc-sh-h"><b>ショートの編集台</b><button class="x" data-act="close" aria-label="閉じる">×</button></div>
 <div class="desk">${play(s)}<div><div class="sec" style="margin-top:0">テンプレート（仮）</div><div class="tlist">${Object.entries(TPLS).map(([k,[n,d]])=>`<button data-tpl="${k}" class="${s.tpl===k?'on':''}">${n}<small>${d}</small></button>`).join('')}</div></div></div>
 <div class="sec">つなぐ順（${s.sel.length}カット・${fmt(len(s))}）◀▶で入れ替え</div>${selStrip(s)}
 <div class="sec">素材（押すと末尾に足す）</div>${clipGrid(s,6)}
 <div class="foot"><span class="pc-sub">左のプレビューは選んだ瞬間に変わります。</span><button class="pc-main" data-act="export"${s.sel.length?'':' disabled'}>書き出して予約（21:00）</button></div></div></div>`
''')

# ---------- 3 カードの中で手順が開く（シートを使わない） ----------
P[3] = ('カードの中で開く', '''
.c3{grid-template-columns:96px 1fr}.c3.open{outline:2px solid #141414;border-color:transparent}
.acc{grid-column:1/-1;border-top:1px solid var(--line);margin-top:2px}
.ac{border-bottom:1px solid var(--line);padding:12px 0}.ac:last-child{border:0;padding-bottom:0}
.ac h3{display:flex;align-items:center;gap:10px;margin:0;font-size:14px;cursor:pointer}
.ac h3 i{font-style:normal;width:24px;height:24px;border-radius:50%;background:#efefed;display:grid;place-items:center;font-size:12px;flex:none}
.ac.ok h3 i{background:#141414;color:#fff}.ac.on h3 i{background:#E60012;color:#fff}
.ac h3 small{margin-left:auto;font-weight:500;color:var(--sub);font-size:12px}
.ac .in{margin-top:12px}.ac:not(.on) .in{display:none}
.pv3{display:grid;grid-template-columns:160px 1fr;gap:14px;align-items:end}
.go{display:flex;gap:14px;align-items:center;margin-top:12px}.go .pc-main{flex:1;margin:0}
''', r'''
card:s=>{const o=s.open,sec=(i,t,sm,inner)=>`<div class="ac ${s.step===i?'on':s.step>i?'ok':''}"><h3 data-step="${i}"><i>${s.step>i?'✓':i}</i>${t}<small>${sm}</small></h3><div class="in">${inner()}</div></div>`;
 return `<div class="pc-card c3${o?' open':s.st==='done'?'':' todo'}"><div class="pc-th">${s.st==='none'&&!o?'<div class="pc-empty pc-9x16">まだ<br>ありません</div>':play(s)+`<span class="dur">${fmt(len(s))}</span>`}</div>
 <div class="pc-mt"><b>ショート</b>${pill(s)}<span class="pc-sub">${sub(s)}</span>${o?'<button class="pc-link" data-act="close">閉じる</button>':btns(s)}</div>
 ${o?`<div class="acc">${sec(1,'クリップを選ぶ',s.sel.length+'カット',()=>`<p class="lead">押した順につなぎます。</p>${clipGrid(s)}<div style="margin-top:10px">${selStrip(s)}</div><div class="go"><button class="pc-main" data-act="next"${s.sel.length?'':' disabled'}>次へ</button></div>`)}
 ${sec(2,'テンプレを選ぶ',TPLS[s.tpl][0],()=>`${tplGrid(s,3)}<div class="go"><button class="pc-main" data-act="next">次へ</button></div>`)}
 ${sec(3,'プレビュー',fmt(len(s)),()=>`<div class="pv3">${play(s)}<div><p class="lead">左はカードのサムネと同じものが流れています。気になる所は①②を押して直せます。</p><div class="go"><button class="pc-main" data-act="next">これで投稿へ</button></div></div></div>`)}
 ${sec(4,'投稿',s.step===4?'':'21:00 予約',()=>postForm(s))}</div>`:''}</div>`},
flow:()=>''
''')

# ---------- 4 攻め: 縦プレビューが主役＋暗い編集室 ----------
P[4] = ('縦プレビューが主役', '''
.c4{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px;display:grid;grid-template-columns:200px 1fr;gap:16px}
.c4.todo{outline:2px solid #E60012;border-color:transparent}
.c4 .ph{position:relative}.c4 .ph .pc-pill{position:absolute;left:8px;top:8px;z-index:3;box-shadow:0 1px 4px rgba(0,0,0,.25)}
.c4 .ph .dur{z-index:3}.c4 .pc-empty{aspect-ratio:9/16;font-size:13px}
.c4 h3{font-size:20px;margin:0}.c4 .cuts{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
.c4 .cuts img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:4px;display:block}
.room{position:fixed;inset:0;z-index:500;background:#101010;color:#eee;display:grid;grid-template-rows:auto 1fr auto}
.room .hd{display:flex;align-items:center;gap:12px;padding:12px 18px;border-bottom:1px solid #2a2a2a}.room .hd b{font-size:16px}.room .hd .fill{flex:1}
.room .x{color:#eee}
.room .body{display:grid;grid-template-columns:300px 1fr 300px;min-height:0}
.room .col{overflow:auto;padding:16px}.room .col+.col{border-left:1px solid #2a2a2a}
.room .mid{display:grid;place-items:center;padding:16px;min-height:0}.room .mid .sp{height:min(64vh,620px);width:auto;border-radius:14px;box-shadow:0 0 0 6px #222}
.room .lab{font-size:11.5px;font-weight:800;color:#888;letter-spacing:.06em;margin:0 0 8px}
.room .clips{grid-template-columns:repeat(3,1fr)}.room .clip{background:#222}
.room .tpl{background:#1a1a1a;border-color:#2a2a2a;color:#eee}.room .tpl.on{border-color:#fff}.room .tpl small{color:#999}
.room .tpls{grid-template-columns:repeat(2,1fr)}
.room .tlb{border-top:1px solid #2a2a2a;padding:12px 18px;display:flex;gap:14px;align-items:center}
.room .tl{flex:1;display:flex;gap:3px;height:62px}
.room .tl div{position:relative;min-width:0;background:#222 center/cover;border-radius:6px;outline:2px solid transparent}
.room .tl span{position:absolute;left:4px;top:3px;font:800 11px/1 system-ui;text-shadow:0 0 3px #000}
.room .tl small{position:absolute;right:4px;bottom:3px;font:700 10px/1 ui-monospace,monospace;text-shadow:0 0 3px #000}
.room .tl button{position:absolute;right:2px;top:2px;border:0;background:rgba(0,0,0,.6);color:#fff;border-radius:4px;width:18px;height:18px;font-size:10px;padding:0;cursor:pointer}
.room .tm{font:800 22px/1 ui-monospace,monospace}
.room textarea{background:#1a1a1a;border-color:#2a2a2a;color:#eee}.room .kv span{color:#888}.room .pc-link{color:#eee}
@media(max-width:1000px){.room .body{grid-template-columns:1fr;overflow:auto}.room .col+.col{border:0}.room .mid .sp{height:56vh}.room{overflow:auto;grid-template-rows:auto auto auto}}
@media(max-width:600px){.c4{grid-template-columns:150px 1fr}}
''', r'''
card:s=>`<div class="c4${s.st==='done'?'':' todo'}"><div class="ph">${s.st==='none'?'<div class="pc-empty">まだ<br>ありません</div>':play(s)+`<span class="dur">${fmt(len(s))}</span>`}${pill(s)}</div>
 <div class="pc-mt"><h3>ショート</h3><span class="pc-sub">${sub(s)}</span>${s.sel.length?`<div class="cuts">${s.sel.slice(0,8).map(id=>`<img src="${im(id)}" alt="">`).join('')}</div>`:''}${btns(s,{make:'編集室で作る'})}</div></div>`,
flow:s=>`<div class="room"><div class="hd"><b>ショート編集室</b><span class="pc-sub" style="color:#888">Emma さん ・ 12/3</span><span class="fill"></span><button class="x" data-act="close" aria-label="閉じる">×</button></div>
 <div class="body"><div class="col"><p class="lab">① 素材　押すと下の列に並ぶ</p>${clipGrid(s)}</div>
  <div class="mid">${play(s)}</div>
  <div class="col"><p class="lab">② テンプレート（仮）</p>${tplGrid(s)}<p class="lab" style="margin-top:18px">④ 投稿</p>${postForm(s)}</div></div>
 <div class="tlb"><span class="tm">${fmt(len(s))}</span><div class="tl">${s.sel.map((id,i)=>`<div style="flex:${clip(id).sec};background-image:url(${im(id)})"><span>${i+1}</span><small>${clip(id).sec.toFixed(1)}s</small><button data-mv="${id}|0" aria-label="外す">✕</button></div>`).join('')||'<span class="pc-sub" style="color:#888;align-self:center">左の素材を押すと、ここに並びます</span>'}</div></div></div>`
''')

# ---------- 5 攻め: おまかせ下書き3本から選ぶ ----------
P[5] = ('おまかせ3本から選ぶ', '''
.c5{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px}
.c5.todo{outline:2px solid #E60012;border-color:transparent}
.c5 .hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.c5 .hd b{font-size:16px}.c5 .hd .pc-sub{flex-basis:100%}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:12px 0}
.dr{display:flex;flex-direction:column;gap:6px;position:relative}
.dr .sp{border-radius:10px}.dr .nm{display:flex;justify-content:space-between;font-size:12.5px;font-weight:800}.dr .nm span{color:var(--sub);font-weight:500;font-family:ui-monospace,monospace}
.dr .pc-main{min-height:38px;font-size:13.5px;margin:0}
.dr.pick .sp{outline:3px solid #141414;outline-offset:2px}.dr.off{opacity:.35}
.one{display:grid;grid-template-columns:96px 1fr;gap:12px;margin-top:12px}
.redo{display:flex;gap:16px;border-top:1px solid var(--line);padding-top:8px}
''', r'''
act:{pick:b=>{S.tpl=b.dataset.k;S.sel=AUTO.slice();S.st='todo'},reroll:()=>{AUTO=CLIPS.map(c=>c.id).sort(()=>Math.random()-.5).slice(0,7);R5=(R5+1)%5},
 make:()=>{S.open=true;S.step=1;if(!S.sel.length)S.sel=AUTO.slice()}},
card:s=>{const K=Object.keys(TPLS),T=s.st==='none'?[0,1,2].map(i=>K[(R5+i)%5]):null;
 const head=`<div class="hd"><b>ショート</b>${pill(s)}<span class="pc-sub">${s.st==='none'?'ツアーの素材から、おまかせで3本つくりました。気に入った1本を選ぶと投稿待ちになります。':sub(s)}</span></div>`;
 if(T)return `<div class="c5 todo">${head}<div class="three">${T.map(k=>`<div class="dr"><div class="sp" data-play="${k}|${AUTO.join(',')}"></div><div class="nm">${TPLS[k][0]}<span>${fmt(len({sel:AUTO,tpl:k}))}</span></div><button class="pc-main ghost" data-act="pick" data-k="${k}">これにする</button></div>`).join('')}</div>
  <div class="redo"><button class="pc-link" data-act="make">カットを選び直す</button><button class="pc-link" data-act="reroll">別の3本を作る</button></div></div>`;
 return `<div class="c5${s.st==='done'?'':' todo'}">${head}<div class="one"><div class="pc-th">${play(s)}<span class="dur">${fmt(len(s))}</span></div><div class="pc-mt">${btns(s)}</div></div></div>`},
flow:s=>{const three=['beat','film','title','split','zoom'].filter(k=>k!==s.tpl).slice(0,2);three.unshift(s.tpl);
 const body=[()=>`<p class="lead">おまかせで ${AUTO.length} カット選んであります。外したい・足したいカットを押してください。</p>${clipGrid(s)}`,
 ()=>`<p class="lead">選んだカットで3本並べました。下のテンプレ名で入れ替えられます。</p><div class="three">${three.map(k=>`<div class="dr${s.tpl===k?' pick':''}"><div class="sp" data-play="${k}|${s.sel.join(',')}"></div><div class="nm">${TPLS[k][0]}<span>${fmt(len({sel:s.sel,tpl:k}))}</span></div><button class="pc-main${s.tpl===k?'':' ghost'}" data-tpl="${k}">${s.tpl===k?'選択中':'これにする'}</button></div>`).join('')}</div>
   <p class="lead">ほかのテンプレ: ${Object.keys(TPLS).filter(k=>!three.includes(k)).map(k=>`<button class="pc-link" data-tpl="${k}">${TPLS[k][0]}</button>`).join('　')}</p>`,
 ()=>`<div style="width:220px;margin:0 auto">${play(s)}</div>`,()=>postForm(s)][s.step-1]();
 return `<div class="pc-sheet on"><div data-keep><div class="pc-sh-h"><b>ショートを作る</b><button class="x" data-act="close" aria-label="閉じる">×</button></div>${stepper(s)}${body}
 ${s.step<4?`<div class="btns" style="margin-top:14px"><button class="pc-main" data-act="next"${s.sel.length?'':' disabled'}>次へ</button></div>`:''}</div></div>`}
''')

for n, (name, css, js) in P.items():
    open(f'{n}/index.html', 'w').write(HEAD.format(pre='let AUTO=DEF.slice(),R5=0;' if n==5 else '',n=n, name=name, css=css.strip(), js=js.strip()))
print('ok')
