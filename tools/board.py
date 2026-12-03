# 見比べボードを作る。python3 tools/board.py
import json,html,os
os.chdir(os.path.dirname(__file__)+"/..")
A=[
(1,'いつものカードのまま','フィード・ストーリーと同じ形のカードを1枚足すだけの案。サムネは縦長で、ショートがその場で小さく流れ、右下に長さが出る。「作る」を押すと、今の作り直しシートと同じ下から出るシートで4手順を進む。',
 ['96pxの縦長サムネ＋長さ。ピル・作り直すの位置もストーリーと同じ','下から出るシートに 1クリップ→2テンプレ→3プレビュー→4投稿 の段','書き出し中はピル「作成中」と進み具合の棒。閉じても続く'],
 'いちばん迷わない。本実装も既存の pc-card にほぼ載るので早い'),
(2,'カットの帯つき','カードの下に「つないだ順」の帯を付けた案。帯の幅が各カットの秒数に比例するので、何をどの順で何秒使ったかが開かずに分かる。「作る」は1画面の編集台で、手順を分けずに全部見せる。',
 ['カード上段は案1と同じ。下段に高さ56pxの帯','編集台は左に縦プレビュー、右にテンプレ、下に並び順と素材','テンプレを押すと左のプレビューがすぐ変わる'],
 '作り直す回数が多いならこれ。中身を開かずに確かめられる'),
(3,'カードの中で開く','シートを出さず、カード自体が下に伸びて手順が開く案。済んだ手順は1行に畳まれ「✓ クリップを選ぶ 5カット」と要約が残る。行を押せば戻れる。',
 ['開いている間はカードの縁が黒。ほかのカードは動かない','手順は番号つきの行。今の手順は赤、済んだ手順は黒の✓','サムネの縦プレビューは作業中も流れ続ける'],
 'ゲスト詳細から離れずに作れる。スマホで縦に長くなるのが弱点'),
(4,'縦プレビューが主役（攻め）','右カラムでショートだけ大きく、幅200pxの縦プレビューが常に流れる。使ったカットを8枚まで並べる。「編集室で作る」で暗い全画面の編集室に入り、素材・プレビュー・テンプレと投稿・下のタイムラインを1画面で触る。',
 ['ピルはプレビューの左上に重ねる。カードの中で一番目立つのが動画','編集室は3列＋下にタイムライン。カットの幅は秒数に比例','画面の明るさを落とし、色を見るのを邪魔しない'],
 'Vids系の道具に一番近い。だんどりーの中で浮くのが弱点'),
(5,'おまかせ3本から選ぶ（攻め）','ツアーが終わった時点で、おまかせで選んだカットにテンプレを3種当てた下書きが3本並ぶ案。気に入った1本の「これにする」で投稿待ちになる。直したい時だけ「カットを選び直す」で手順に入る。',
 ['未作成のときは3本の縦プレビューが横に並んで流れる','選んだ後は案1と同じ形のカードに戻る','「別の3本を作る」でカットとテンプレの組み合わせを入れ替え'],
 '押す回数が一番少ない。おまかせの選びが外れると結局手順に入る'),
]
E=html.escape
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>
<dl>{''.join(f'<dt>{k}</dt><dd>{E(v)}</dd>' for k,v in zip(['カード','作る','状態'],pts))}</dl><p class="u">向き: {E(u)}</p>
<a class="op" href="{n}/" target="_blank" rel="noopener">ショート案{n}を押して試す →</a></div>
<div class="im"><a href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-pc.jpg" alt="ショート案{n} カード"><span>右カラム（上はストーリーのカード）</span></a><a href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-flow.jpg" alt="ショート案{n} 作る画面"><span>「作る」を押した先</span></a></div></article>''' for n,t,d,pts,u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="favicon.svg">
<title>ショート欄5案 | 見比べボード</title><meta property="og:title" content="だんどりー ゲスト詳細「ショート」欄 5案"><meta property="og:description" content="ストーリーの下に入れるショートの投稿・編集欄。番号で選んでください"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta property="og:url" content="https://yukitchy.github.io/mina-dandori-short-01/"><meta property="og:image" content="https://yukitchy.github.io/mina-dandori-short-01/shots/og.jpg">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1360px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #151413}}
header img{{width:150px;display:block}}.tag{{display:inline-block;background:#151413;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid #151413;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#151413;border-left:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid #151413}}.brief div{{padding:14px 16px 14px 0}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
article{{display:grid;grid-template-columns:380px 1fr;gap:36px;padding:40px 0;border-bottom:1px solid #151413}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;font-stretch:62%;color:#3F6E1E}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
dl{{display:grid;grid-template-columns:56px 1fr;gap:6px 12px;margin:0 0 14px;font-size:14px;border-top:2px solid #151413;padding-top:12px}}dt{{font-weight:700;color:#3F6E1E}}dd{{margin:0}}
.u{{color:#6E695F}}.op{{display:block;text-align:center;background:#151413;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#3F6E1E}}
.im{{display:grid;grid-template-columns:1fr 1.5fr;gap:14px;align-items:start}}.im a{{display:block;color:#6E695F;text-decoration:none;font-size:12px}}.im img{{width:100%;display:block;border:2px solid #151413;background:#fff}}.im span{{display:block;margin-top:4px}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:960px){{article{{grid-template-columns:1fr}}header{{display:block}}header img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>ショート欄 5案</h1>
<p class="say">だんどりーのゲスト詳細で、ストーリーの下にショートの欄を入れる案を5つ作りました。1〜3は今のフィード・ストーリーと同じ形を守り、作る画面の出し方だけ変えています。4と5は少し攻めた案です。5案とも、ピルは今と同じ4色に「作成中」を足しただけで、ボタンは「作る」「作り直す」「インスタで見る」「予約する（21:00）」で揃えました。上の帯で状態を切り替えたり、「作る」を押してクリップ選びから投稿まで流したりできます。気に入った番号を教えてください。</p></div></header>
<div class="brief"><div><b>置き場所</b>ゲスト詳細の右カラム、ストーリーの下</div><div><b>作るもの</b>ツアー素材のモンタージュ（アフターのみ）</div><div><b>流れ</b>クリップ→テンプレ→プレビュー→投稿</div><div><b>本実装</b>案が決まってから（土屋カエデ）</div></div>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>カードの部品（pc-card・ピル・pc-main・pc-link）は server.py の現行CSSをそのまま写しています。新しく足したのは「作成中」のピルと長さの札だけです。</li><li>テンプレートの5種（ビート切り・フィルム・大見出し・2分割・ゆっくりズーム）は見た目の仮置きです。中身はテンプレ調査（編集コックピット第一弾）で差し替えます。</li><li>素材は秋葉原のお店の写真をクリップに見立てたダミーです。押した結果は保存されません。再読み込みで最初に戻ります。</li></ul></div>
</div></body></html>''')
