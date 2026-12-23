"""Gera as páginas de menu (início e lista de edições de cada obra) a partir de edicoes.json.
Uso: python3 _ferramentas/gerar.py   (rodar na raiz do repositório)"""
import json, html, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(R, "_ferramentas", "edicoes.json"), encoding="utf-8"))
e = html.escape

def fonts(pre):
    return "".join(f"@font-face{{font-family:'Poppins';font-weight:{w};font-display:swap;src:url({pre}assets/fonts/poppins-latin-{w}-normal.woff2) format('woff2')}}\n" for w in (200,300,400,500,600))

CSS = """
:root{--bg:#EEEFEF;--surface:#FFFFFF;--ink:#1F2123;--muted:#5C6064;--line:#D4D7D9;--band:#6B6F72;--band-ink:#FFFFFF;--band-line:#A9ADB0;--soft:#E3E5E7}
@media (prefers-color-scheme:dark){:root{--bg:#18191A;--surface:#222426;--ink:#EEEFF0;--muted:#A3A7AA;--line:#35383B;--band:#3A3D40;--band-ink:#F2F3F4;--band-line:#6B6F72;--soft:#2C2F32;color-scheme:dark}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Poppins,"Segoe UI",system-ui,sans-serif;font-weight:300;font-size:15.5px;line-height:1.65}
img{max-width:100%;display:block}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.topbar{background:var(--band);color:var(--band-ink);font-size:12.5px;padding-top:env(safe-area-inset-top,0px)}
.topbar .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;padding-block:10px;border-bottom:1px solid rgba(255,255,255,.25)}
.topbar b{font-weight:500}
.hero{background:var(--band);color:var(--band-ink);position:relative;overflow:hidden}
.hero svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.hero svg path{fill:none;stroke:var(--band-line);stroke-width:1.3;opacity:.55}
.hero .wrap{position:relative;padding-block:56px 64px;display:grid;gap:22px}
.hero img.logo{width:min(220px,55%)}
.eyebrow{font-size:11.5px;font-weight:500;letter-spacing:.24em;text-transform:uppercase}
h1{margin:0;font-size:clamp(30px,5vw,50px);font-weight:200;letter-spacing:.06em;text-transform:uppercase;line-height:1.05}
h1 em{display:block;font-style:normal;font-weight:500;letter-spacing:0;text-transform:none;font-size:1.1em;margin-top:6px}
.hero p{max-width:56ch;opacity:.9;margin:0}
main .wrap{padding-block:48px 72px}
.list{display:grid;gap:18px}
.ed{display:grid;grid-template-columns:150px 1fr auto;gap:28px;align-items:center;background:var(--surface);border:1px solid var(--line);padding:24px 28px;text-decoration:none}
.ed.atual{border-radius:0 80px 0 0}
.num{font-size:54px;font-weight:600;line-height:.9}
.num small{display:block;font-size:11px;font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.ed h2{margin:0;font-size:20px;font-weight:500}
.ed p{margin:6px 0 0;color:var(--muted);font-size:14px;max-width:60ch}
.tags{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}
.tags span{font-size:11.5px;background:var(--soft);padding:4px 10px;border-radius:999px}
.badge{display:inline-block;font-size:10.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;background:var(--ink);color:var(--bg);padding:4px 10px;border-radius:999px;margin-left:8px;vertical-align:middle}
.acts{display:grid;gap:8px;justify-items:stretch;min-width:170px}
.btn{display:block;text-align:center;text-decoration:none;font-size:13px;font-weight:500;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--surface)}
.btn.pri{background:var(--band);color:var(--band-ink);border-color:var(--band)}
.btn:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.obra{display:grid;grid-template-columns:320px 1fr;background:var(--surface);border:1px solid var(--line);text-decoration:none;overflow:hidden;border-radius:0 90px 0 0}
.obra img{width:100%;height:100%;object-fit:cover;aspect-ratio:4/5}
.obra div{padding:32px;display:grid;align-content:center;gap:10px}
.obra h2{margin:0;font-size:28px;font-weight:500}
.obra p{margin:0;color:var(--muted)}
.obra .btn{justify-self:start;margin-top:10px}
.foot{background:var(--band);color:var(--band-ink);font-size:12px;padding-bottom:env(safe-area-inset-bottom,0px)}
.foot .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;padding-block:18px}
.foot b{font-weight:600;font-size:15px}
.back{display:inline-block;color:var(--band-ink);text-decoration:none;font-size:13px;opacity:.85}
@media (max-width:760px){
 .ed{grid-template-columns:1fr;gap:14px;padding:20px}
 .ed.atual{border-radius:0 50px 0 0}
 .acts{grid-template-columns:1fr 1fr;min-width:0}
 .acts .btn.pri{grid-column:1/-1}
 .obra{grid-template-columns:1fr;border-radius:0 60px 0 0}
 .obra img{aspect-ratio:16/10}
 .obra div{padding:22px}
}
"""

def lines():
    s=[11]
    def r():
        s[0]=(s[0]*16807)%2147483647; return (s[0]-1)/2147483646
    d=''; x=30
    while x<1400:
        a=120+r()*420; dx=(1 if r()>.5 else -1)*(24+r()*36); b=a+90
        d+=f'M{x:.0f} 0V{a:.0f}C{x:.0f} {a+45:.0f} {x+dx:.0f} {a+45:.0f} {x+dx:.0f} {b:.0f}V900 '
        x+=58+r()*40
    return f'<svg viewBox="0 0 1400 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="{d}"/></svg>'

def page(title, pre, body, desc, img=None):
    og = f'<meta property="og:image" content="{D.get("url_base","")}{img}">' if img else ''
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
{og}
<style>{fonts(pre)}{CSS}</style>
</head>
<body>
<div class="topbar"><div class="wrap"><b>Eng. Everton Lima</b><span>Setor de Inteligência de Obras — Aldann Construções</span></div></div>
{body}
<footer class="foot"><div class="wrap"><b>Aldann</b><span>Boletins de Obras · Aldann Construções</span></div></footer>
</body>
</html>
"""

# início
cards=""
for o in D["obras"]:
    eds=sorted(o["edicoes"],key=lambda x:-x["numero"]); u=eds[0]
    cards+=f"""<a class="obra" href="{o['slug']}/"><img src="{o['imagem']}" alt="{e(o['nome'])}"><div><span class="eyebrow" style="color:var(--muted)">{len(eds)} {'edição' if len(eds)==1 else 'edições'}</span><h2>{e(o['nome'])}</h2><p>{e(o['descricao'])}</p><p>Última edição: nº {u['numero']:02d} · {e(u['mes'])}</p><span class="btn pri">Ver boletins ›</span></div></a>"""
body=f"""<header class="hero">{lines()}<div class="wrap"><span class="eyebrow">Aldann Construções</span><h1>Boletins<em>de Obras.</em></h1><p>Acompanhe a evolução dos empreendimentos Aldann, edição a edição.</p></div></header>
<main><div class="wrap"><div class="list">{cards}</div></div></main>"""
open(os.path.join(R,"index.html"),"w",encoding="utf-8").write(page("Boletins de Obras Aldann","",body,"Boletins de obras dos empreendimentos Aldann Construções."))

# página de cada obra
for o in D["obras"]:
    eds=sorted(o["edicoes"],key=lambda x:-x["numero"])
    items=""
    for i,ed in enumerate(eds):
        base=f"{ed['pasta']}/"
        tags="".join(f"<span>{e(t)}</span>" for t in ed.get("destaques",[]))
        acts=f'<a class="btn pri" href="{base}">Ver boletim</a>'
        if ed.get("pdf"): acts+=f'<a class="btn" href="{base}{ed["pdf"]}">PDF</a>'
        if ed.get("video"): acts+=f'<a class="btn" href="{base}{ed["video"]}">Vídeo</a>'
        items+=f"""<article class="ed{' atual' if i==0 else ''}"><div class="num"><small>Edição</small>{ed['numero']:02d}</div><div><h2>{e(ed['mes'])}{'<span class="badge">Mais recente</span>' if i==0 else ''}</h2><p>{e(ed['resumo'])}</p><div class="tags">{tags}</div></div><div class="acts">{acts}</div></article>"""
    body=f"""<header class="hero">{lines()}<div class="wrap"><a class="back" href="../">‹ Todos os empreendimentos</a><img class="logo" src="../{o['logo']}" alt="{e(o['nome'])}"><h1>Boletins<em>de Obras.</em></h1><p>Todas as edições do boletim do {e(o['nome'])}, da mais recente à primeira.</p></div></header>
<main><div class="wrap"><div class="list">{items}</div></div></main>"""
    os.makedirs(os.path.join(R,o["slug"]),exist_ok=True)
    open(os.path.join(R,o["slug"],"index.html"),"w",encoding="utf-8").write(page(f"Boletins de Obras {o['nome']}","../",body,f"Todas as edições do Boletim de Obras do {o['nome']}.",o["imagem"]))
print("ok")
