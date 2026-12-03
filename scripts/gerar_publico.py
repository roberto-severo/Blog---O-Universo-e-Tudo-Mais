#!/usr/bin/env python3
"""Gera docs/index.html (site público, só leitura) a partir de site/index.html.

O site do Claude lê as crônicas do banco do Claude; a versão pública lê
docs/posts.json, gerado por scripts/sincronizar.py.
"""
import pathlib, shutil, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
src = (raiz / "site" / "index.html").read_text(encoding="utf-8")

inicio = "  const db=await window.claude?.use?.(\"db\");"
fim = "    ()=>{clearTimeout(timer);postsEl.innerHTML='<div class=\"empty\"><b>Deu ruim.</b> Não consegui abrir as crônicas agora.</div>'});"
a, b = src.index(inicio), src.index(fim) + len(fim)
# nome do site no GoatCounter (contador de visitas do site público); vazio = contador escondido
GOATCOUNTER = "ouniverso"

publico = '''  canWrite=false;sampler=null;
  const GC="__GC__";
  if(/^[a-z0-9-]+$/.test(GC)){
    const sc=document.createElement("script");sc.async=true;sc.src="https://gc.zgo.at/count.js";
    sc.dataset.goatcounter="https://"+GC+".goatcounter.com/count";document.head.append(sc);
    // o GoatCounter processa as visitas em lotes de alguns segundos: tenta ler o total algumas vezes
    let vistos=0;
    const lerTotal=()=>fetch("https://"+GC+".goatcounter.com/counter/TOTAL.json?t="+Date.now(),{cache:"no-store"}).then(r=>r.ok?r.json():null)
      .then(j=>{const n=parseInt(String(j&&j.count||"").replace(/\\D/g,""),10);if(n>vistos){vistos=n;mostrarVisitas(n)}}).catch(()=>{});
    [0,4000,15000,40000].forEach(ms=>setTimeout(lerTotal,ms));
  }
  try{
    const r=await fetch("posts.json",{cache:"no-cache"});
    if(!r.ok)throw new Error(r.status);
    const lista=await r.json();
    clearTimeout(timer);loaded=true;posts=Array.isArray(lista)?lista:[];render();
  }catch(e){clearTimeout(timer);postsEl.innerHTML='<div class="empty"><b>Deu ruim.</b> Não consegui abrir as crônicas agora.</div>'}'''
publico = publico.replace("__GC__", GOATCOUNTER)
corpo = src[:a] + publico + src[b:]
if "window.claude" in corpo.replace('window.claude?.hot', ''):
    # só o carregamento muda; o resto da página não usa recursos do Claude
    pass

titulo_fim = corpo.index("</title>") + len("</title>")
cabeca = corpo[:titulo_fim]
resto = corpo[titulo_fim:]
html = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<meta name="description" content="Memórias, causos do dia a dia e conclusões precipitadas sobre a vida.">\n'
        + cabeca + '\n</head>\n<body>\n' + resto.strip() + '\n</body>\n</html>\n')
docs = raiz / "docs"
docs.mkdir(exist_ok=True)
(docs / "index.html").write_text(html, encoding="utf-8")
shutil.copytree(raiz / "site" / "img", docs / "img", dirs_exist_ok=True)
(docs / ".nojekyll").write_text("")
if not (docs / "posts.json").exists():
    (docs / "posts.json").write_text("[]\n")
print("docs/index.html gerado")
