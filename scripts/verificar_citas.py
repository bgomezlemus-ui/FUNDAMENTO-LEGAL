#!/usr/bin/env python3
"""Segunda revisión: busca cada cita de dudas-concretas.md en el texto extraído de los PDF.

No usa lft_articulos.json ni el código del extractor. Comprueba que la cita exista y,
cuando se indica página, que comience en ella. Las citas que cruzan páginas se buscan
tras quitar encabezados, pies y notas de reforma.
Uso: python3 -I scripts/verificar_citas.py
"""
import re
import subprocess
import sys

RUIDO = re.compile(
    r"^\s*(?:LEY FEDERAL DEL TRABAJO|CONSTITUCIÓN POLÍTICA DE LOS ESTADOS UNIDOS MEXICANOS|"
    r"CÁMARA DE DIPUTADOS.*|Secretaría General|Secretaría de Servicios Parlamentarios|"
    r"Última Reforma DOF \S+|\d+ de \d+)\s*$|"
    r"^\s{8,}.*\b(?:reformad[oa]|adicionad[oa]|derogad[oa]|recorrid[oa]|Reformad[oa]|Adicionad[oa])\b.*$|"
    r"^\s*(?:\d+\s+)?(?:\(Edición Vespertina\)\s*)?.*DIARIO OFICIAL.*$")


def cargar(ruta):
    paginas = open(ruta, encoding="utf-8").read().split("\f")
    texto, inicio = "", []
    for p in paginas:
        inicio.append(len(texto))
        lineas = [l for l in p.split("\n") if not RUIDO.match(l)]
        limpio = re.sub(r"\s+", " ", " ".join(lineas)).strip()
        texto += limpio + " "
    return texto, inicio


def pagina(inicio, pos):
    return max(i for i, ini in enumerate(inicio, 1) if ini <= pos)


fuentes = {
    "LFT": "fuentes/LFT.txt",
    "CPEUM": "fuentes/CPEUM.txt",
    "ref26": "fuentes/decretos/LFT_ref26_30nov12.txt",
    "ref30": "fuentes/decretos/LFT_ref30_01may19.txt",
}
textos = {k: cargar(v) for k, v in fuentes.items()}
bloques = re.findall(r"^> «(.*)»\n— (.*)$", open("dudas-concretas.md", encoding="utf-8").read(), re.M)
fallos = 0
for cita, ref in bloques:
    clave = ("CPEUM" if ref.startswith("CPEUM") else "ref26" if "ref26" in ref
             else "ref30" if "ref30" in ref else "LFT")
    texto, inicio = textos[clave]
    trozos = [t.strip() for t in cita.split("[…]")]
    halladas = [m.start() for m in re.finditer(re.escape(trozos[0]), texto)]
    ok = bool(halladas) and all(t in texto for t in trozos)
    pag = re.search(r"p\. (\d+)", ref)
    paginas = sorted({pagina(inicio, h) for h in halladas})
    if ok and pag:
        ok = int(pag[1]) in paginas
    fallos += not ok
    print("OK  " if ok else "FALLA", clave, paginas, "|", ref, "|", cita[:50])
print(f"\n{len(bloques)} citas, {fallos} fallas")
sys.exit(1 if fallos else 0)
