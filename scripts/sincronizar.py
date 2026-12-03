#!/usr/bin/env python3
"""Copia as crônicas do banco do Claude para o repositório.

Uso: python3 scripts/sincronizar.py PASTA_DO_DUMP
PASTA_DO_DUMP tem um JSON por crônica (como o ArtifactData salva com out_dir:
<pasta>/posts/<id>.json, e as notas em <pasta>/notas/<pessoa>.json, e as imagens em <pasta>/fotos/<id>.jpg). Gera docs/posts.json (lido pelo site público),
posts/<data>-<id>.md e posts/desenhos/<data>-<id>.svg, apagando os que
não existem mais no Claude.
"""
import json, pathlib, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
dump = pathlib.Path(sys.argv[1])
arquivos = sorted((dump / "posts").glob("*.json")) or sorted(dump.glob("*.json"))

posts = []
for f in arquivos:
    d = json.loads(f.read_text(encoding="utf-8"))
    d = d.get("data", d)
    pid = f.stem
    posts.append({
        "id": pid,
        "title": str(d.get("title", "")).strip(),
        "tag": d.get("tag", "Cotidiano"),
        "date": d.get("date", ""),
        "body": str(d.get("body", "")).strip(),
        "createdAt": d.get("createdAt", 0),
        "sample": bool(d.get("sample", False)),
        "art": d.get("art", "") if isinstance(d.get("art"), str) else "",
        "foto": d.get("foto", "") if isinstance(d.get("foto"), str) else "",
        "legenda": str(d.get("legenda", "") or "").strip(),
    })
# notas dos leitores: <dump>/notas/<pessoa>.json com {"v": {id_da_cronica: 0..5}}
# sem a pasta notas no dump, mantém as médias que já estavam publicadas
soma = {}
if not (dump / "notas").is_dir():
    antigo = raiz / "docs" / "posts.json"
    if antigo.exists():
        for q in json.loads(antigo.read_text(encoding="utf-8")):
            if isinstance(q.get("nota"), dict) and q["nota"].get("n"):
                soma[q["id"]] = [q["nota"]["media"] * q["nota"]["n"], q["nota"]["n"]]
for f in sorted((dump / "notas").glob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    d = d.get("data", d)
    for pid, x in (d.get("v") or {}).items():
        if isinstance(x, (int, float)) and 0 <= x <= 5:
            t = soma.setdefault(pid, [0, 0]); t[0] += x; t[1] += 1
for p in posts:
    if p["id"] in soma:
        t, n = soma[p["id"]]
        p["nota"] = {"media": round(t / n, 2), "n": n}
posts.sort(key=lambda p: (p["date"], p["createdAt"]), reverse=True)

docs = raiz / "docs"; docs.mkdir(exist_ok=True)

# imagens das crônicas: o Claude guarda cada uma como asset (id de 32 letras/números).
# Copie os arquivos baixados para <dump>/fotos/<id>.<ext>; os que já estão em docs/fotos ficam.
import re, shutil
pfotos = docs / "fotos"; pfotos.mkdir(exist_ok=True)
usadas = set()
for p in posts:
    fid = p.pop("foto")
    if not re.fullmatch(r"[0-9a-f]{32}", fid):
        continue
    destino = pfotos / f"{fid}.jpg"
    novas = sorted((dump / "fotos").glob(f"{fid}*")) if (dump / "fotos").is_dir() else []
    if novas:
        shutil.copyfile(novas[0], destino)
    if destino.exists():
        p["fotoArq"] = f"fotos/{fid}.jpg"; usadas.add(destino)
for velha in pfotos.glob("*"):
    if velha not in usadas:
        velha.unlink()
(docs / "posts.json").write_text(json.dumps(posts, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

pmd = raiz / "posts"; pdes = pmd / "desenhos"
pmd.mkdir(exist_ok=True); pdes.mkdir(exist_ok=True)
manter = set()
for p in posts:
    nome = f"{p['date']}-{p['id']}"
    titulo = p["title"].replace('"', '\\"')
    md = (f'---\ntitulo: "{titulo}"\nassunto: "{p["tag"]}"\ndata: {p["date"]}\n'
          f'exemplo: {"true" if p["sample"] else "false"}\n---\n\n{p["body"]}\n')
    (pmd / f"{nome}.md").write_text(md, encoding="utf-8"); manter.add(pmd / f"{nome}.md")
    if p["art"]:
        (pdes / f"{nome}.svg").write_text(p["art"].strip() + "\n", encoding="utf-8"); manter.add(pdes / f"{nome}.svg")
for velho in list(pmd.glob("*.md")) + list(pdes.glob("*.svg")):
    if velho not in manter:
        velho.unlink()
print(f"{len(posts)} crônicas sincronizadas")
