"""Gera os playbooks visuais (HTML) da pasta funil-principal a partir dos .md.
Um HTML por etapa (ao lado do .md) e o GERAL (geral/PLAYBOOK-GERAL.html) com tudo junto.
Fonte da verdade: os .md. Editar o .md e rodar:  python3 gerar_html.py
Imagens: ![legenda](caminho/relativo/ao/md.jpg). Imagens em linhas seguidas viram uma fileira."""
import html
import pathlib
import re

AQUI = pathlib.Path(__file__).parent
VERSAO = "versão 1 · 25/11/2026"

# (pasta, arquivo md, título curto)
PARTES = [
    ("fp-oferta", "playbook/1-OFERTA.md", "1 · Oferta irresistível"),
    ("fp-copy-pagina", "playbook/2-COPY.md", "2 · Copy da página"),
    ("fp-pagina", "playbook/3-PAGINA.md", "3 · A página"),
    ("fp-whatsapp", "playbook/4-WHATSAPP.md", "4 · Atendimento no WhatsApp"),
    ("fp-call", "playbook/5-CALL.md", "5 · Call de vendas"),
    ("fp-criativos", "playbook/6-CRIATIVOS.md", "6 · Criativos"),
]

CSS = """
:root{--ink:#14213d;--mut:#5b6577;--bg:#f6f7fb;--card:#fff;--co:#f4a340;--az:#1b2f5e;--ln:#e3e6ee}
@media(prefers-color-scheme:dark){:root{--ink:#eef1f8;--mut:#a6afc2;--bg:#0f1524;--card:#18203a;--co:#f4a340;--az:#9db4ff;--ln:#2b3556}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 -apple-system,Segoe UI,Roboto,sans-serif}
header{padding:48px 20px 28px;max-width:1040px;margin:0 auto}header small{color:var(--mut);letter-spacing:.08em;text-transform:uppercase;font-size:12px}
header h1{margin:6px 0 0;font-size:34px;line-height:1.15}
nav{max-width:1040px;margin:0 auto;padding:0 20px 8px;display:flex;flex-wrap:wrap;gap:8px}
nav a{font-size:13px;color:var(--ink);text-decoration:none;border:1px solid var(--ln);background:var(--card);border-radius:99px;padding:5px 12px}
nav a.on{background:var(--co);border-color:var(--co);color:#14213d;font-weight:700}
main{max-width:1040px;margin:0 auto;padding:0 20px 80px}
section.parte{margin-top:34px}
section.parte>h1{font-size:28px;border-left:6px solid var(--co);padding-left:12px;margin:48px 0 16px}
h2{font-size:22px;margin:32px 0 10px;color:var(--az)}h3{font-size:17px;margin:22px 0 6px}
p{margin:10px 0}ul,ol{padding-left:22px}li{margin:4px 0}
table{border-collapse:collapse;width:100%;margin:14px 0;background:var(--card);border-radius:10px;overflow:hidden;font-size:14.5px}
th,td{border:1px solid var(--ln);padding:8px 10px;text-align:left;vertical-align:top}th{background:rgba(244,163,64,.18)}
blockquote{margin:14px 0;padding:10px 16px;border-left:4px solid var(--co);background:var(--card);border-radius:0 10px 10px 0;color:var(--ink)}
code{background:rgba(120,130,160,.18);padding:1px 6px;border-radius:5px;font-size:.92em}
pre{background:var(--card);border:1px solid var(--ln);border-radius:10px;padding:14px;overflow:auto;font-size:13.5px;line-height:1.5}
pre code{background:none;padding:0}
.fila{display:flex;gap:14px;flex-wrap:wrap;margin:16px 0;align-items:flex-start}
figure{margin:0;flex:1 1 240px;max-width:100%}figure img{width:100%;height:auto;border-radius:10px;border:1px solid var(--ln);cursor:zoom-in;display:block}
figcaption{font-size:12.5px;color:var(--mut);margin-top:4px}
hr{border:0;border-top:1px solid var(--ln);margin:26px 0}
.z{position:fixed;inset:0;background:rgba(0,0,0,.85);display:flex;align-items:center;justify-content:center;z-index:9;overflow:auto;cursor:zoom-out}
.z img{max-width:96vw;max-height:96vh}
@media(max-width:600px){header h1{font-size:26px}}
"""
JS = "document.querySelectorAll('figure img').forEach(i=>i.onclick=()=>{const d=document.createElement('div');d.className='z';d.innerHTML='<img src=\"'+i.src+'\">';d.onclick=()=>d.remove();document.body.appendChild(d)});"


def inline(t, base):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t


def img_html(linha, base):
    m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", linha.strip())
    cap, src = m.group(1), m.group(2)
    if base:
        src = base + src
    c = f"<figcaption>{html.escape(cap)}</figcaption>" if cap else ""
    return f'<figure><img src="{src}" loading="lazy">{c}</figure>'


def md_para_html(md, base=""):
    linhas = md.split("\n")
    out, i = [], 0
    while i < len(linhas):
        l = linhas[i]
        if l.strip().startswith("```"):
            bloco, i = [], i + 1
            while i < len(linhas) and not linhas[i].strip().startswith("```"):
                bloco.append(linhas[i]); i += 1
            out.append("<pre><code>" + html.escape("\n".join(bloco)) + "</code></pre>"); i += 1; continue
        if re.match(r"!\[", l.strip()):
            fila = []
            while i < len(linhas) and re.match(r"!\[", linhas[i].strip()):
                fila.append(img_html(linhas[i], base)); i += 1
            out.append('<div class="fila">' + "".join(fila) + "</div>"); continue
        m = re.match(r"(#{1,3}) (.*)", l)
        if m:
            n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2), base)}</h{n}>"); i += 1; continue
        if l.strip() == "---":
            out.append("<hr>"); i += 1; continue
        if l.startswith("|"):
            tab = []
            while i < len(linhas) and linhas[i].startswith("|"):
                tab.append(linhas[i]); i += 1
            cab = [c.strip() for c in tab[0].strip("|").split("|")]
            corpo = [[c.strip() for c in r.strip("|").split("|")] for r in tab[2:]]
            h = "".join(f"<th>{inline(c, base)}</th>" for c in cab)
            b = "".join("<tr>" + "".join(f"<td>{inline(c, base)}</td>" for c in r) + "</tr>" for r in corpo)
            out.append(f"<table><tr>{h}</tr>{b}</table>"); continue
        if l.startswith(">"):
            q = []
            while i < len(linhas) and linhas[i].startswith(">"):
                q.append(linhas[i].lstrip("> ")); i += 1
            out.append("<blockquote>" + "<br>".join(inline(x, base) for x in q) + "</blockquote>"); continue
        if re.match(r"\s*([-*]|\d+\.) ", l):
            ordenada = bool(re.match(r"\s*\d+\.", l)); itens = []
            while i < len(linhas) and re.match(r"\s*([-*]|\d+\.) ", linhas[i]):
                itens.append(re.sub(r"^\s*([-*]|\d+\.) ", "", linhas[i])); i += 1
            tag = "ol" if ordenada else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, base)}</li>" for x in itens) + f"</{tag}>"); continue
        if l.strip() == "":
            i += 1; continue
        par = [l]; i += 1
        while i < len(linhas) and linhas[i].strip() and not re.match(r"(#|\||>|!\[|```|---|\s*([-*]|\d+\.) )", linhas[i]):
            par.append(linhas[i]); i += 1
        out.append("<p>" + inline(" ".join(par), base) + "</p>")
    return "\n".join(out)


def pagina(titulo, corpo, nav_ativo, nav):
    links = "".join(f'<a class="{"on" if h == nav_ativo else ""}" href="{h}">{t}</a>' for t, h in nav)
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{titulo}</title><style>{CSS}</style></head><body><header><small>Funil Principal · Vissia · {VERSAO}</small><h1>{titulo}</h1></header>"
            f"<nav>{links}</nav><main>{corpo}</main><script>{JS}</script></body></html>")


def main():
    ler = lambda p: (AQUI / p).read_text(encoding="utf-8")
    # menu: relativo a cada local
    def nav_de(prefixo):
        return [("Geral", prefixo + "geral/PLAYBOOK-GERAL.html")] + [(t, prefixo + f"{pasta}/playbook/{pathlib.Path(md).stem}.html") for pasta, md, t in PARTES]
    # cada parte
    for pasta, md, titulo in PARTES:
        arq = AQUI / pasta / md
        corpo = md_para_html(arq.read_text(encoding="utf-8"))
        saida = arq.with_suffix(".html")
        nav = [("Geral", "../../geral/PLAYBOOK-GERAL.html")] + [(t, f"../../{p}/playbook/{pathlib.Path(m).stem}.html") for p, m, t in PARTES]
        saida.write_text(pagina(titulo, corpo, saida.name, nav), encoding="utf-8")
        print("ok", saida.relative_to(AQUI))
    # geral
    partes = [f'<section class="parte">{md_para_html(ler("geral/GERAL.md"), base="")}</section>']
    for pasta, md, titulo in PARTES:
        arq = AQUI / pasta / md
        base = f"../{pasta}/{pathlib.Path(md).parent}/"
        partes.append(f'<section class="parte" id="{pasta}">' + md_para_html(arq.read_text(encoding="utf-8"), base=base) + "</section>")
    nav = [("Geral", "PLAYBOOK-GERAL.html")] + [(t, f"#{p}") for p, m, t in PARTES]
    (AQUI / "geral/PLAYBOOK-GERAL.html").write_text(pagina("Funil Principal: do produto ao fechamento", "\n".join(partes), "PLAYBOOK-GERAL.html", nav), encoding="utf-8")
    print("ok geral/PLAYBOOK-GERAL.html")


if __name__ == "__main__":
    main()
