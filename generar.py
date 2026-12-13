#!/usr/bin/env python3
"""Genera la web estática de créditos de TIEMPO HONDO a partir de datos/*.json.

Uso: python3 generar.py
- Un JSON por documental (datos/ep001.json, datos/ep002.json…) → una página epNNN/index.html.
- index.html lista todos los documentales.
- Sin dependencias, sin recursos externos, sin analítica ni cookies.
"""
import glob, html, json, os

RAIZ = os.path.dirname(os.path.abspath(__file__))
CANAL = "TIEMPO HONDO"
e = html.escape


def pagina(titulo, cuerpo, ruta_css):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<link rel="stylesheet" href="{ruta_css}">
</head>
<body>
<main>
{cuerpo}
</main>
<footer><p>{CANAL} · Documentales en español sobre la Tierra y nosotros</p></footer>
</body>
</html>
"""


def enlace(url, texto):
    return f'<a href="{e(url)}" rel="noopener">{e(texto)}</a>' if url else e(texto)


def lic(d, nombre):
    url = d["licencias"].get(nombre)
    return enlace(url, nombre) if url else e(nombre)


def episodio(d):
    ep = d["episodio"]
    by = [c for c in d["commons"] if c["licencia"].startswith("CC BY")]
    libres = [c for c in d["commons"] if not c["licencia"].startswith("CC BY")]
    fila = lambda c: f'<li><cite>{enlace(c["enlace"], c["titulo"])}</cite> — {e(c["autor"])} — {lic(d, c["licencia"])}{" · " + e(c["nota"]) if c.get("nota") else ""}</li>'
    m = d["musica"]
    partes = [
        f'<p class="volver"><a href="../">← Todos los documentales</a></p>',
        f'<header><p class="ep">{e(CANAL)} · {e(ep)}</p><h1>{e(d["titulo"])}</h1><p class="meta">Créditos y fuentes · actualizados el {e(d["fecha_creditos"])}</p></header>',
        '<nav aria-label="Secciones"><a href="#transparencia">Transparencia</a><a href="#fuentes">Fuentes científicas</a><a href="#cc-by">Imágenes y vídeos CC BY</a><a href="#musica">Música</a><a href="#otros">Otros recursos</a><a href="#libres">Dominio público y CC0</a></nav>',
        '<section id="transparencia"><h2>Transparencia</h2><ul>' + "".join(f"<li>{e(t)}</li>" for t in d["transparencia"]) + "</ul></section>",
        f'<section id="fuentes"><h2>Fuentes científicas <span class="n">{len(d["fuentes"])}</span></h2><ol class="fuentes">'
        + "".join(f'<li>{e(f["referencia"])}. <em>{e(f["revista"])}</em>. {enlace(f["enlace"], f["enlace"])}</li>' for f in d["fuentes"]) + "</ol></section>",
        f'<section id="cc-by"><h2>Imágenes y vídeos con licencia Creative Commons Atribución <span class="n">{len(by)}</span></h2><p class="nota">De Wikimedia Commons. Título — autor — licencia.</p><ul class="lista">'
        + "".join(fila(c) for c in by) + "</ul></section>",
        f'<section id="musica"><h2>Música</h2><p>{enlace(m["enlace"], m["autor"])} · {lic(d, m["licencia"])}</p><ul class="temas">'
        + "".join(f"<li>«{e(t)}»</li>" for t in m["temas"]) + "</ul></section>",
        '<section id="otros"><h2>Otros recursos</h2><ul class="lista">' + "".join(fila(c) for c in d["otros"]) + "</ul></section>",
        f'<section id="libres"><h2>Dominio público y CC0 <span class="n">{len(libres)}</span></h2><p class="nota">La atribución no es obligatoria; se incluye por cortesía.</p><ul class="lista">'
        + "".join(fila(c) for c in libres) + "</ul></section>",
    ]
    return pagina(f'Créditos · {ep} · {CANAL}', "\n".join(partes), "../estilo.css")


def main():
    eps = []
    for ruta in sorted(glob.glob(os.path.join(RAIZ, "datos", "ep*.json"))):
        d = json.load(open(ruta, encoding="utf-8"))
        carpeta = os.path.join(RAIZ, d["episodio"].lower())
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, "index.html"), "w", encoding="utf-8") as f:
            f.write(episodio(d))
        eps.append(d)
    lista = "".join(f'<li><a href="{e(d["episodio"].lower())}/"><span class="ep">{e(d["episodio"])}</span> {e(d["titulo"])}</a></li>' for d in eps)
    cuerpo = f'<header><p class="ep">{CANAL}</p><h1>Créditos y fuentes</h1><p class="meta">Atribuciones, licencias y estudios científicos de cada documental.</p></header><ul class="episodios">{lista}</ul>'
    with open(os.path.join(RAIZ, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina(f"Créditos · {CANAL}", cuerpo, "estilo.css"))
    print(f"{len(eps)} documental(es) generados")


if __name__ == "__main__":
    main()
