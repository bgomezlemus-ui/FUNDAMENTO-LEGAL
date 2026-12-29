#!/usr/bin/env python3
"""Verifica plan-serie.md contra el texto extraído del PDF (fuentes/LFT.txt).

No usa lft_articulos.json: vuelve a leer artículos, derogados, títulos y capítulos.
Uso: python3 -I scripts/verificar_plan.py [ruta_del_plan]
"""
import re
import sys
import unicodedata

ART = re.compile(r"^\s*Artículo\s+(\d+)(?:o\.)?(-[A-ZÑ]{1,2}\b)?(?:\s+(Bis|Ter|Quáter|Quinquies))?\s*(?:\.-|\.|-)\s*(.*)$")


def plano(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ]+", " ", "".join(c for c in s if not unicodedata.combining(c))).strip()


def leer_ley():
    lineas = []
    for l in open("fuentes/LFT.txt", encoding="utf-8").read().replace("\f", "\n").split("\n"):
        if l.strip() == "TRANSITORIOS":
            break
        if re.match(r"\s*(LEY FEDERAL DEL TRABAJO$|CÁMARA DE DIPUTADOS|Secretaría General$|"
                    r"Secretaría de Servicios|Última Reforma DOF|\d+ de \d+$)", l):
            continue
        lineas.append(l)
    arts, titulo, cap, nombres = [], None, None, {}
    for i, l in enumerate(lineas):
        t = re.match(r"^\s{15,}(?:TITULO|TÍTULO)\s+(.+?)\s*$", l)
        c = re.match(r"^\s{15,}(?:CAPITULO|CAPÍTULO|Capitulo|Capítulo)\s+([IVXL]+(?:\s+(?:BIS|TER|Bis))?)\s*$", l)
        if t or c:
            if t:
                titulo, cap = plano(t[1]), None
            else:
                cap = plano(c[1])
            j = i + 1
            while not lineas[j].strip():
                j += 1
            partes = []  # el nombre puede ocupar varias líneas seguidas
            while (lineas[j].strip() and " DOF " not in lineas[j]
                   and not re.match(r"\s*(Artículo|Capítulo|Título|Sección|CAPITULO)", lineas[j])):
                partes.append(lineas[j].strip())
                j += 1
            nombres[titulo, cap] = plano(" ".join(partes))
            continue
        m = ART.match(l)
        if m:
            num = m[1] + (m[2] or "") + (f" {m[3]}" if m[3] else "")
            arts.append((num, titulo, cap, bool(re.fullmatch(r"\(?Se deroga\)?\.?", m[4].strip()))))
    return arts, nombres


def main(ruta):
    arts, nombres = leer_ley()
    pos = {a[0]: i for i, a in enumerate(arts)}
    errores, titulo, siguiente, ep, caps = [], None, 0, 1, set()
    for linea in open(ruta, encoding="utf-8"):
        h = re.match(r"## Título (.+?)(?: - (.+))?$", linea.strip())
        if h:
            titulo = plano(h[1])
            real = nombres.get((titulo, None), None)
            if real is None or plano(h[2] or "") != real:
                errores.append(f"título: {linea.strip()} (ley: {real!r})")
            continue
        if not linea.startswith("| ") or linea.startswith("| Episodios") or linea.startswith("| ---"):
            continue
        eps, rango, etiqueta, vig, der = [c.strip() for c in linea.strip().strip("|").split("|")]
        extremos = rango.split(" a ")
        i, j = pos[extremos[0]], pos[extremos[-1]] + 1
        g = arts[i:j]
        if i != siguiente:
            errores.append(f"{rango}: hueco o traslape")
        siguiente = j
        d = [a[0] for a in g if a[3]]
        v = len(g) - len(d)
        if v != int(vig):
            errores.append(f"{rango}: vigentes {vig}, son {v}")
        esperado = "—" if not d else "Todos" if v == 0 else ", ".join(d)
        if der != esperado:
            errores.append(f"{rango}: derogados no coinciden")
        claves = {(a[1], a[2]) for a in g}
        if len(claves) != 1 or next(iter(claves))[0] != titulo:
            errores.append(f"{rango}: mezcla capítulos o está en otro título")
        cap = g[0][2]
        m = re.match(r"Capítulo (.+?)(?: - (.+)| \(sin denominación\))?$", etiqueta)
        if m:
            caps.add((titulo, cap))
            if plano(m[1]) != cap or plano(m[2] or "") != nombres[titulo, cap]:
                errores.append(f"{rango}: capítulo «{etiqueta}» (ley: {cap} / {nombres[titulo, cap]!r})")
            completo = [a[0] for a in arts if (a[1], a[2]) == (titulo, cap)]
            if [a[0] for a in g] != completo:
                errores.append(f"{rango}: no abarca el capítulo completo")
        elif cap is not None:
            errores.append(f"{rango}: falta el nombre del capítulo")
        if v == 0:
            if eps != "Solo mención":
                errores.append(f"{rango}: bloque derogado con episodio")
        else:
            n = [int(x) for x in eps.split(" a ")]
            if n[0] != ep or n[-1] < n[0] or n[-1] - n[0] + 1 > v:
                errores.append(f"{rango}: numeración de episodios {eps}")
            ep = n[-1] + 1
    faltan = {(a[1], a[2]) for a in arts if a[2]} - caps
    texto = open(ruta, encoding="utf-8").read()
    total_der = sum(a[3] for a in arts)
    if siguiente != len(arts):
        errores.append("el plan no llega al último artículo")
    if faltan:
        errores.append(f"capítulos sin fila: {faltan}")
    for frase in (f"{len(arts)} artículos", f"{total_der} están derogados", f"es de {ep - 1} episodios"):
        if frase not in texto:
            errores.append(f"encabezado: falta «{frase}»")
    print(f"{len(arts)} artículos, {total_der} derogados, {ep - 1} episodios, {len(errores)} errores")
    print("\n".join(errores))
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "plan-serie.md"))
