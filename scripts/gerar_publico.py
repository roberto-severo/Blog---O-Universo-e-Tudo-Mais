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
    const GCURL="https://"+GC+".goatcounter.com";
    // caminho fixo no GoatCounter, o mesmo no github.io e em universo.rsevero.com, para somar visitas e notas
    const PREF="/Blog---O-Universo-e-Tudo-Mais";
    window.goatcounter=Object.assign(window.goatcounter||{},{path:()=>PREF});
    const sc=document.createElement("script");sc.async=true;sc.src="https://gc.zgo.at/count.js";
    sc.dataset.goatcounter=GCURL+"/count";document.head.append(sc);
    const ler=path=>fetch(GCURL+"/counter/"+encodeURIComponent(path)+".json").then(r=>r.ok?r.json():null)
      .then(j=>parseInt(String(j&&j.count||"0").replace(/\\D/g,""),10)||0).catch(()=>0);
    // visitas = acessos à página inicial (as notas são gravadas em outros caminhos e não entram aqui).
    // O GoatCounter processa em lotes e guarda o total em cache por até 4 horas: tenta ler algumas vezes.
    let vistos=0;
    // o GoatCounter grava a página inicial sem a barra final; lê as duas formas e fica com a maior
    const pInicio=PREF;
    const lerVisitas=()=>Promise.all([ler(pInicio),ler(pInicio+"/")])
      .then(c=>{const n=Math.max(c[0],c[1]);if(n>vistos){vistos=n;mostrarVisitas(n)}});
    [0,4000,15000,40000].forEach(ms=>setTimeout(lerVisitas,ms));
    // notas anônimas: cada nota vira um acesso a /nota/<crônica>/<0-5>; um voto por crônica neste navegador
    try{mine=JSON.parse(localStorage.getItem("notasPublicas")||"{}")||{}}catch(e){mine={}}
    const base=PREF+"/";
    const caminho=(pid,n)=>base+"nota/"+pid+"/"+n;
    canVote=true;
    votoPublico=(pid,n)=>{
      try{localStorage.setItem("notasPublicas",JSON.stringify(mine))}catch(e){}
      const enviar=()=>window.goatcounter&&window.goatcounter.count&&window.goatcounter.count({path:caminho(pid,n),title:"Nota "+n,no_session:true});
      if(window.goatcounter&&window.goatcounter.count)enviar();else sc.addEventListener("load",enviar);
    };
    const pedidos={};
    buscarExtra=pid=>{
      if(pedidos[pid])return;pedidos[pid]=1;
      Promise.all([0,1,2,3,4,5].map(n=>ler(caminho(pid,n)))).then(c=>{
        const n=c.reduce((x,y)=>x+y,0);if(!n)return;
        extraNotas[pid]={t:c.reduce((x,y,i)=>x+y*i,0),n};render();
      });
    };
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
        '<meta name="description" content="Memórias, histórias do dia a dia e conclusões precipitadas sobre a vida.">\n'
        + cabeca + '\n</head>\n<body>\n' + resto.strip() + '\n</body>\n</html>\n')
docs = raiz / "docs"
docs.mkdir(exist_ok=True)
(docs / "index.html").write_text(html, encoding="utf-8")
shutil.copytree(raiz / "site" / "img", docs / "img", dirs_exist_ok=True)
(docs / ".nojekyll").write_text("")
if not (docs / "posts.json").exists():
    (docs / "posts.json").write_text("[]\n")
print("docs/index.html gerado")
