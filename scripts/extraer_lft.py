#!/usr/bin/env python3
"""Separa la LFT (texto de `pdftotext -layout`) por artículo -> lft_articulos.json.

Uso: python3 -I scripts/extraer_lft.py fuentes/LFT.txt lft_articulos.json
"""
import json
import re
import sys

SUFIJOS = "Bis|Ter|Quáter|Quater|Quinquies|Sexies|Septies"
RE_ART = re.compile(
    rf"^\s*Artículo\s+(\d+)(?:o\.)?(-[A-ZÑ]{{1,2}}\b)?(?:\s+({SUFIJOS}))?\s*(?:\.-|\.|-)\s*(.*)$")
ORD = ("PRIMERO|SEGUNDO|TERCERO|CUARTO|QUINTO|SEXTO|SEPTIMO|SÉPTIMO|OCTAVO|NOVENO|DECIMO|DÉCIMO|"
       "ONCE|DOCE|TRECE|CATORCE|QUINCE|DIECISEIS|DIECISÉIS")
RE_TIT = re.compile(rf"^\s{{15,}}(?:TITULO|TÍTULO|Título)\s+(?:{ORD})(?:\s+BIS)?\s*$")
RE_CAP = re.compile(r"^\s{15,}(?:CAPITULO|CAPÍTULO|Capitulo|Capítulo)\s+[IVXL]+(?:\s+(?:BIS|TER|Bis|Ter|bis))?\s*$")
RE_SEC = re.compile(r"^\s*Sección\s+(?:Primera|Segunda|Tercera|Cuarta|Quinta|Sexta|Séptima|Octava|Novena)\s*$")
RE_NOTA = re.compile(
    r"^\s{8,}(?:(?:Artículo|Párrafo|Fracción|Inciso|Apartado|Numeral|Capítulo|Sección|Título|Denominación|"
    r"Encabezado)\b.*\b(?:DOF|adicionad[oa]|reformad[oa]|derogad[oa])\b|"
    r"(?:Fe de erratas|Reforma DOF|Nota:|Derogad[oa] DOF|Reformad[oa] DOF|Adicionad[oa] DOF).*)")
RE_ENCABEZADO = re.compile(
    r"^\s*(?:LEY FEDERAL DEL TRABAJO|CÁMARA DE DIPUTADOS DEL H\. CONGRESO.*|Secretaría General|"
    r"Secretaría de Servicios Parlamentarios|Última Reforma DOF \S+)\s*$")
RE_PIE = re.compile(r"^\s*\d+ de \d+\s*$")
RE_MARCA = re.compile(r"^(?:[IVXL]+(?:\s+(?:Bis|Ter|Quáter|Quinquies|Sexies))?\.|[a-zñ]\)|\d+\.)\s")


def lineas_limpias(ruta):
    """Devuelve (página, línea) sin encabezados ni pies, hasta los transitorios de la ley."""
    paginas = open(ruta, encoding="utf-8").read().split("\f")
    salida, iniciado = [], False
    for num, pagina in enumerate(paginas, 1):
        ls = [l.rstrip() for l in pagina.split("\n")]
        # el encabezado ocupa las primeras líneas de cada página; el pie, las últimas
        ls = [l for i, l in enumerate(ls)
              if not (i < 8 and RE_ENCABEZADO.match(l)) and not RE_PIE.match(l)]
        while ls and not ls[0].strip():
            ls.pop(0)
        while ls and not ls[-1].strip():
            ls.pop()
        for l in ls:
            if iniciado and l.strip() == "TRANSITORIOS":
                return salida
            if not iniciado and l.strip() == "TITULO PRIMERO":
                iniciado = True
            if iniciado:
                salida.append((num, l))
    raise SystemExit("No se encontró el apartado TRANSITORIOS de la ley")


def parrafos(lineas):
    out, actual = [], []
    for l in lineas:
        s = re.sub(r"\s+", " ", l).strip()
        if actual and (not s or RE_MARCA.match(s)):
            out.append(" ".join(actual))
            actual = []
        if s:
            actual.append(s)
    if actual:
        out.append(" ".join(actual))
    return "\n".join(out)


def extraer(ruta):
    arts, art = [], None
    titulo = capitulo = seccion = None
    encabezado = None          # 'titulo' | 'capitulo' mientras se lee su denominación
    en_nota = False
    for pagina, linea in lineas_limpias(ruta):
        s = re.sub(r"\s+", " ", linea).strip()
        if RE_TIT.match(linea):
            titulo, capitulo, seccion, encabezado, art, en_nota = s, None, None, "titulo", None, False
            continue
        if RE_CAP.match(linea):
            capitulo, seccion, encabezado, art, en_nota = s, None, "capitulo", None, False
            continue
        if RE_SEC.match(linea):
            seccion, encabezado, art, en_nota = s, "seccion", None, False
            continue
        m = RE_ART.match(linea)
        if m:
            numero = m[1] + (m[2] or "") + (f" {m[3]}" if m[3] else "")
            art = {"numero": numero, "titulo": titulo, "capitulo": capitulo,
                   "seccion": seccion,
                   "lineas": [linea],
                   "notas": [], "pagina_pdf": pagina, "pagina_final": pagina, "resto": m[4]}
            arts.append(art)
            encabezado, en_nota = None, False
            continue
        if RE_NOTA.match(linea) or (en_nota and s and linea.startswith(" " * 8)
                                    and re.search(r"DOF|de incapacidades", s)):
            en_nota = True
            if art is not None:
                art["notas"].append(s)
            continue
        if s:
            en_nota = False
        if encabezado:
            if s:
                if encabezado == "titulo":
                    titulo += " — " + s if " — " not in titulo else " " + s
                elif encabezado == "capitulo":
                    capitulo += " — " + s if " — " not in capitulo else " " + s
                else:
                    seccion += " — " + s if " — " not in seccion else " " + s
            continue
        if art is not None:
            art["lineas"].append(linea)
            if s:
                art["pagina_final"] = pagina
    for a in arts:
        ls = a.pop("lineas")
        # art. 513: las tablas a columnas se conservan con su disposición original
        corte = next((i for i, l in enumerate(ls) if l.strip() == "TABLA DE ENFERMEDADES DE TRABAJO"), len(ls))
        a["texto"] = parrafos(ls[:corte]) + "".join("\n" + l for l in ls[corte:])
        # notas editoriales que no van sangradas como las demás
        m = re.search(r"\s*\n\s*(Artículo reformado DOF[^\n]*Reformado en su totalidad.*|Nota: El decreto de reforma.*)$",
                      a["texto"], re.S)
        if m:
            a["notas"].append(re.sub(r"\s+", " ", m[1]))
            a["texto"] = a["texto"][:m.start()]
        cuerpo = " ".join([a.pop("resto")] + a["texto"].split("\n")[1:]).strip()
        a["estado"] = "derogado" if re.fullmatch(r"\(?Se deroga\)?\.?", cuerpo) else "vigente"
    return arts


if __name__ == "__main__":
    arts = extraer(sys.argv[1])
    claves = ["numero", "titulo", "capitulo", "seccion", "texto", "notas", "estado", "pagina_pdf", "pagina_final"]
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        json.dump([{k: a[k] for k in claves} for a in arts], f, ensure_ascii=False, indent=1)

    bases = [int(re.match(r"\d+", a["numero"])[0]) for a in arts]
    faltan = sorted(set(range(min(bases), max(bases) + 1)) - set(bases))
    repetidos = sorted({a["numero"] for a in arts if sum(b["numero"] == a["numero"] for b in arts) > 1})
    desorden = [(x["numero"], y["numero"]) for x, y, i, j in zip(arts, arts[1:], bases, bases[1:]) if j < i]
    print(f"artículos: {len(arts)}  rango: {min(bases)}-{max(bases)}")
    print(f"derogados: {sum(a['estado'] == 'derogado' for a in arts)}")
    print(f"números base faltantes: {faltan}")
    print(f"repetidos: {repetidos}")
    print(f"fuera de orden: {desorden}")
