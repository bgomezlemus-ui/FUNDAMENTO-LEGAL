#!/usr/bin/env python3
"""Genera cotejo-episodio-1.md y guion-episodio-1-corregido.md, y verifica las citas.

Columna 1: debe aparecer literalmente en guion-episodio-1.md.
Columna 2: cada cita «…» debe aparecer en el texto extraído, en la página indicada.
Uso: python3 -I scripts/episodio1.py
"""
import re
import sys

# (frase del guion, [(fuente, página, referencia, cita)], dictamen, corrección)
F = []


def fila(frase, citas, dictamen, correccion="Sin cambio."):
    F.append((frase, citas, dictamen, correccion))


def L(pag, ref, cita):
    return ("LFT", pag, "LFT, " + ref, cita)


def C(pag, ref, cita):
    return ("CPEUM", pag, "CPEUM, " + ref, cita)


fila("Tu trabajo no es una mercancía",
     [L(2, "art. 3o.", "No es artículo de comercio")], "CORRECTO",
     "Sin cambio. «Mercancía» es una paráfrasis sencilla.")
fila("esta ley vale en toda la República",
     [L(1, "art. 1o.", "La presente Ley es de observancia general en toda la República")], "CORRECTO")
fila("se aplica a las relaciones de trabajo del artículo 123, Apartado A, de la Constitución",
     [L(1, "art. 1o.", "rige las relaciones de trabajo comprendidas en el artículo 123, Apartado A, de la Constitución")],
     "CORRECTO")
fila("A grandes rasgos, el trabajo en el sector privado",
     [C(145, "art. 123, A", "Entre los obreros, jornaleros, empleados domésticos, artesanos y de una manera general, todo contrato de trabajo:"),
      C(11, "art. 3o., fr. VII", "se normarán por el apartado A del artículo 123")],
     "IMPRECISO",
     "«Los contratos de trabajo en general». Aclarar que no equivale a sector privado: las universidades autónomas también están en el A.")
fila("¿Y si trabajas en una secretaría del gobierno federal? En general, te corresponde el Apartado B, que tiene su propia ley.",
     [C(154, "art. 123, B", "Entre los Poderes de la Unión y sus trabajadores:"),
      ("LFTSE", 1, "LFTSE, art. 1o.", "La presente Ley es de observancia general para los titulares y trabajadores de las dependencias de los Poderes de la Unión")],
     "CORRECTO")
fila("Lupita trabaja en una tienda. Entonces, esta ley es para ella.",
     [L(4, "art. 8o.", "Trabajador es la persona física que presta a otra, física o moral, un trabajo personal subordinado.")],
     "CORRECTO", "Sin cambio. Supone que Lupita presta un trabajo subordinado, como indica la historia.")
fila("El artículo 2 busca equilibrio y justicia social.",
     [L(1, "art. 2o.", "Las normas del trabajo tienden a conseguir el equilibrio entre los factores de la producción y la justicia social")],
     "CORRECTO")
fila("que te respeten, que no te discriminen, que tengas seguridad social, un salario remunerador, capacitación y un lugar seguro",
     [L(1, "art. 2o.", "se respeta plenamente la dignidad humana del trabajador"),
      L(1, "art. 2o.", "se tiene acceso a la seguridad social y se percibe un salario remunerador"),
      L(1, "art. 2o.", "se cuenta con condiciones óptimas de seguridad e higiene para prevenir riesgos de trabajo")],
     "CORRECTO")
fila("Incluye derechos que se ejercen en grupo, como asociarse, la huelga y la contratación colectiva.",
     [L(1, "art. 2o.", "tales como la libertad de asociación, autonomía, el derecho de huelga y de contratación colectiva")],
     "CORRECTO")
fila("el primer párrafo se reformó el 15 de enero de 2026. Hoy menciona expresamente un entorno laboral libre de violencias.",
     [L(1, "art. 2o.", "en un entorno libre de violencias y con respeto pleno a los derechos humanos"),
      L(1, "art. 2o., nota", "Párrafo reformado DOF 15-01-2026")],
     "CORRECTO", "Sin cambio. La fecha es la de publicación en el DOF.")
fila("el trabajo no es artículo de comercio. Es un derecho y un deber social.",
     [L(2, "art. 3o.", "El trabajo es un derecho y un deber social. No es artículo de comercio")], "CORRECTO")
fila("Luego prohíbe la discriminación.",
     [L(2, "art. 3o.", "No podrán establecerse condiciones que impliquen discriminación entre los trabajadores")], "CORRECTO")
fila("La edad no tiene que ver con saber cobrar. Eso puede ser discriminación.",
     [L(2, "art. 3o.", "discriminación entre los trabajadores por motivo de origen étnico o nacional, género, edad"),
      L(37, "art. 133, fr. I", "Negarse a aceptar trabajadores por razón de origen étnico o nacional, género, edad")],
     "CORRECTO", "Sin cambio. El art. 133, fr. I, refuerza el ejemplo, porque trata de la contratación.")
fila("No: es una calificación que el puesto exige. El propio artículo 3 permite esa distinción.",
     [L(2, "art. 3o.", "No se considerarán discriminatorias las distinciones, exclusiones o preferencias que se sustenten en las calificaciones particulares que exija una labor determinada.")],
     "CORRECTO")
fila("¿lo que piden sirve para hacer el trabajo?",
     [L(2, "art. 3o.", "calificaciones particulares que exija una labor determinada")], "IMPRECISO",
     "«¿El trabajo de verdad exige lo que piden?» La ley pide exigencia, no mera utilidad.")
fila("La ley las distingue.",
     [L(2, "art. 3o. Bis", "Acoso sexual, una forma de violencia")], "IMPRECISO",
     "La ley define «acoso sexual», no «acoso» en general. Ajustar el subtítulo y la frase.")
fila("Hostigamiento: hay una relación de subordinación real y quien agrede ejerce ese poder, con palabras, con actos físicos o con ambos.",
     [L(2, "art. 3o. Bis, a)", "el ejercicio del poder en una relación de subordinación real de la víctima frente al agresor en el ámbito laboral, que se expresa en conductas verbales, físicas o ambas")],
     "IMPRECISO", "Añadir «en el trabajo».")
fila("un jefe que humilla constantemente a su empleada",
     [L(2, "art. 3o. Bis, a)", "que se expresa en conductas verbales, físicas o ambas")], "IMPRECISO",
     "Quitar «constantemente»: la definición no exige repetición.")
fila("es una forma de violencia en la que no existe subordinación, pero sí un ejercicio abusivo de poder que deja a la víctima indefensa y en riesgo",
     [L(2, "art. 3o. Bis, b)", "si bien no existe la subordinación, hay un ejercicio abusivo del poder que conlleva a un estado de indefensión y de riesgo para la víctima")],
     "CORRECTO")
fila("Puede ocurrir entre compañeros.",
     [L(2, "art. 3o. Bis, b)", "si bien no existe la subordinación")], "NO VERIFICADO",
     "Se conserva. El texto no menciona a los compañeros; es una inferencia a partir de la falta de subordinación.")
fila("Y basta un solo evento: la ley no exige que se repita.",
     [L(2, "art. 3o. Bis, b)", "independientemente de que se realice en uno o varios eventos")], "CORRECTO",
     "Sin cambio. Se refiere solo al acoso sexual.")
fila("en los artículos 47 y 51, veremos qué consecuencias puede haber",
     [L(15, "art. 47, fr. VIII", "actos inmorales o de hostigamiento y/o acoso sexual contra cualquier persona"),
      L(20, "art. 51, fr. II", "hostigamiento y/o acoso sexual, malos tratamientos")], "CORRECTO")
fila("Centro de Conciliación: la autoridad donde se busca un acuerdo.",
     [L(2, "art. 3o. Ter, fr. III", "Los Centros de conciliación de las entidades federativas o el Centro Federal de Conciliación y Registro Laboral, según corresponda")],
     "IMPRECISO", "«El centro local o federal, según el caso». La idea de buscar un acuerdo procede del art. 684-B, no del 3o. Ter.")
fila("Tribunal: el juez laboral.",
     [L(2, "art. 3o. Ter, fr. VI", "Tribunal: El juez laboral")], "CORRECTO")
fila("día significa día hábil, a menos que diga expresamente días naturales",
     [L(2, "art. 3o. Ter, fr. V", "Día: Se hace referencia a día hábil, salvo que expresamente se mencione que se trata de días naturales")],
     "CORRECTO")
fila("Artículo 1: la ley vale en todo el país.",
     [L(1, "art. 1o.", "rige las relaciones de trabajo comprendidas en el artículo 123, Apartado A")], "IMPRECISO",
     "Añadir «para el trabajo del Apartado A».")
fila("hostigamiento y acoso no son lo mismo",
     [L(2, "art. 3o. Bis, b)", "Acoso sexual")], "IMPRECISO", "«Hostigamiento y acoso sexual».")
fila("Pista: tu firma no siempre lo arregla todo.",
     [L(3, "art. 5o.", "no producirá efecto legal, ni impedirá el goce y el ejercicio de los derechos"),
      L(4, "art. 5o., fr. XIII", "Renuncia por parte del trabajador de cualquiera de los derechos o prerrogativas consignados en las normas de trabajo.")],
     "IMPRECISO", "La renuncia de derechos nunca surte efecto. «Pista: aunque firmes, renunciar a tus derechos no vale.»")
fila("última reforma DOF 14-05-2026",
     [L(1, "portada", "Última reforma publicada 14-05-2026")], "CORRECTO")

CAMBIOS = [
    ("A grandes rasgos, el trabajo en el sector privado: la tienda, la fábrica, el restaurante, la casa donde alguien labora.",
     "A grandes rasgos, los contratos de trabajo en general: la tienda, la fábrica, el restaurante, la casa donde alguien labora. Ojo: no es lo mismo que «sector privado». Las universidades autónomas, por ejemplo, también están aquí."),
    ("La pregunta clave es: ¿lo que piden sirve para hacer el trabajo?",
     "La pregunta clave es: ¿el trabajo de verdad exige lo que piden?"),
    ("### Artículo 3 Bis: hostigamiento y acoso\n", "### Artículo 3 Bis: hostigamiento y acoso sexual\n"),
    ("La ley las distingue.", "La ley distingue el hostigamiento del acoso sexual."),
    ("Hostigamiento: hay una relación de subordinación real y", "Hostigamiento: en el trabajo, hay una relación de subordinación real y"),
    ("un jefe que humilla constantemente a su empleada", "un jefe que usa su puesto para humillar a su empleada"),
    ("Centro de Conciliación: la autoridad donde se busca un acuerdo.",
     "Centro de Conciliación: el centro local o federal, según el caso, donde se busca un acuerdo."),
    ("Artículo 1: la ley vale en todo el país.",
     "Artículo 1: la ley vale en todo el país para el trabajo del Apartado A."),
    ("Artículo 3 Bis: hostigamiento y acoso no son lo mismo.",
     "Artículo 3 Bis: hostigamiento y acoso sexual no son lo mismo."),
    ("Pista: tu firma no siempre lo arregla todo.",
     "Pista: aunque firmes, renunciar a tus derechos no vale."),
]

FUENTES = {"LFT": "fuentes/LFT.txt", "CPEUM": "fuentes/CPEUM.txt", "LFTSE": "fuentes/LFTSE.txt"}
RUIDO = re.compile(
    r"^\s*(?:LEY FEDERAL DEL TRABAJO|CONSTITUCIÓN POLÍTICA DE LOS ESTADOS UNIDOS MEXICANOS|"
    r"LEY FEDERAL DE LOS TRABAJADORES AL SERVICIO DEL ESTADO.*|REGLAMENTARIA DEL APARTADO.*|"
    r"CÁMARA DE DIPUTADOS.*|Secretaría General|Secretaría de Servicios Parlamentarios|"
    r"Última Reforma DOF \S+|\d+ de \d+)\s*$")
NOTA = re.compile(r"^\s{8,}.*\b(?:reformad[oa]|adicionad[oa]|derogad[oa])\b.*$")


def paginas(ruta, con_notas):
    out = []
    for p in open(ruta, encoding="utf-8").read().split("\f"):
        ls = [l for l in p.split("\n") if not RUIDO.match(l) and (con_notas or not NOTA.match(l))]
        out.append(re.sub(r"\s+", " ", " ".join(ls)).strip())
    return out


def main():
    guion = open("guion-episodio-1.md", encoding="utf-8").read()
    cache = {(k, n): paginas(v, n) for k, v in FUENTES.items() for n in (False, True)}
    fallos, ncitas = [], 0
    for frase, citas, _, _ in F:
        if frase not in guion:
            fallos.append(("guion", frase))
        for fuente, pag, ref, cita in citas:
            ncitas += 1
            ps = cache[fuente, ref.endswith(("nota", "portada"))]
            # la cita debe comenzar en la página indicada (puede continuar en la siguiente)
            doble = ps[pag - 1] + " " + (ps[pag] if pag < len(ps) else "")
            i = doble.find(cita)
            if not 0 <= i <= len(ps[pag - 1]):
                donde = [n for n, t in enumerate(ps, 1) if cita in t]
                fallos.append((ref, pag, donde, cita))
    print(f"{len(F)} frases, {ncitas} citas, {len(fallos)} fallas")
    for f in fallos:
        print("FALLA", f)
    if fallos:
        sys.exit(1)

    conteo = {d: sum(f[2] == d for f in F) for d in ("CORRECTO", "IMPRECISO", "INCORRECTO", "NO VERIFICADO")}
    md = ["# Cotejo del episodio 1: artículos 1o. a 3o. Ter", "",
          "Consulta: 29-12-2026. LFT (última reforma DOF 14-05-2026), CPEUM (DOF 07-10-2026) y LFTSE (DOF 15-01-2026). "
          "Las páginas son las de los PDF de `fuentes/`. También se cotejan las frases del guion que remiten a otros artículos.", "",
          "Resultado: " + ", ".join(f"{v} {k}" for k, v in conteo.items()) + ".", "",
          "| Frase del guion | Texto literal | Artículo y página | Dictamen | Corrección propuesta |",
          "|---|---|---|---|---|"]
    for frase, citas, dic, corr in F:
        md.append("| {} | {} | {} | {} | {} |".format(
            frase, "<br>".join(f"«{c[3]}»" for c in citas),
            "<br>".join(f"{c[2]}, p. {c[1]}" for c in citas), dic, corr))
    md += ["", "## Omisiones que no son errores (no se aplicaron)", "",
           "- El art. 2o. reformado añade también «con respeto pleno a los derechos humanos».",
           "- El art. 3o. se reformó igualmente el 15-01-2026: habla de «igualdad sustantiva» y de un entorno libre de discriminación y violencias.",
           "- El art. 2o. tutela además la igualdad sustantiva frente al patrón.",
           "- El personal de estados y municipios se rige por leyes locales (CPEUM, arts. 115, fr. VIII, y 116, fr. VI); el guion no lo menciona."]
    open("cotejo-episodio-1.md", "w", encoding="utf-8").write("\n".join(md) + "\n")

    texto = guion
    for viejo, nuevo in CAMBIOS:
        assert texto.count(viejo) == 1, viejo
        texto = texto.replace(viejo, nuevo)
    open("guion-episodio-1-corregido.md", "w", encoding="utf-8").write(texto)
    print(conteo, len(CAMBIOS), "cambios")


if __name__ == "__main__":
    main()
