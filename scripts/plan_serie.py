#!/usr/bin/env python3
"""Genera plan-serie.md a partir de lft_articulos.json.

Cada episodio se define por su primer artículo y su tema; abarca hasta el artículo
anterior al inicio del siguiente, de modo que ningún artículo queda fuera ni repetido.
Los temas son una agrupación editorial propia, no rótulos de la ley.
Uso: python3 -I scripts/plan_serie.py
"""
import json

EPISODIOS = """
1|Ámbito de la ley, trabajo digno y definiciones
4|Libertad de trabajo, orden público y supletoriedad
8|Trabajador, trabajador de confianza, patrón e intermediarios
12|Subcontratación
16|Empresa, interpretación y disposiciones finales del título
20|Relación de trabajo, edad mínima y contrato escrito
25|Contenido del contrato y trabajo fuera del lugar habitual o en el extranjero
29|Menores, validez de contratos y nulidad de renuncias
35|Duración de la relación de trabajo
39-A|Periodo de prueba, capacitación inicial, estabilidad y sustitución patronal
42|Suspensión de la relación de trabajo
46|Rescisión por el patrón (causas y aviso de despido)
48|Despido: reinstalación, indemnización y salarios vencidos
51|Rescisión por el trabajador
53|Terminación de la relación de trabajo
56|Condiciones de trabajo e igualdad
58|Jornada de trabajo y reforma de las 40 horas
65|Tiempo extraordinario
69|Días de descanso semanal y obligatorio
76|Vacaciones, prima vacacional
82|Salario, integración y aguinaldo
90|Salario mínimo
98|Protección del salario y descuentos
108|Pago del salario, preferencia de créditos y prohibiciones
117|Reparto de utilidades (PTU): derecho y porcentaje
123|Reparto de utilidades (PTU): cálculo, excepciones y reglas
132|Obligaciones de las personas empleadoras
133|Prohibiciones a las personas empleadoras
134|Obligaciones y prohibiciones de las personas trabajadoras
136|Vivienda e Infonavit: fondo y aportaciones
146|Vivienda: créditos, habitaciones en arrendamiento y acciones
153-A|Capacitación y adiestramiento: derecho, objetivos y comisiones
153-I|Productividad y capacitación
153-Q|Comités estatales, constancias de competencias y acciones
154|Preferencia, antigüedad, ascenso y prima de antigüedad
163|Invenciones de los trabajadores
164|Trabajo de las mujeres, maternidad y paternidad
173|Trabajo de menores
181|Trabajos especiales: regla general y trabajadores de confianza
187|Buques: sujetos, contratos y jornada
196|Buques: viajes, descansos y obligaciones
208|Buques: rescisión, terminación e inspección
215|Tripulaciones aeronáuticas: sujetos y representación
221|Tripulaciones aeronáuticas: jornada, descanso y salario
236|Tripulaciones aeronáuticas: obligaciones y prohibiciones
243|Tripulaciones aeronáuticas: suspensión, terminación y contrato colectivo
246|Trabajo ferrocarrilero
256|Autotransportes
265|Maniobras de servicio público en zonas federales
279|Personas trabajadoras del campo: definiciones y contratos
282|Personas trabajadoras del campo: seguridad, obligaciones y prohibiciones
285|Agentes de comercio y semejantes
291-A|Plataformas digitales: concepto, jornada, salario y contrato
291-K|Plataformas digitales: obligaciones, terminación y protección
292|Deportistas profesionales
304|Artistas intérpretes o ejecutantes (incluye inteligencia artificial)
311|Trabajo a domicilio
330-A|Teletrabajo
331|Personas trabajadoras del hogar
343-A|Trabajadores en minas
344|Hoteles, restaurantes, bares y propinas
351|Industria o talleres familiares
353-A|Médicos residentes
353-J|Universidades autónomas
354|Coaliciones, sindicatos y libertad sindical
364|Registro de sindicatos
371|Estatutos y elección de directivas
373|Rendición de cuentas, obligaciones, prohibiciones y disolución sindical
381|Federaciones y confederaciones
386|Contrato colectivo: concepto y celebración
391|Contrato colectivo: contenido y efectos
397|Contrato colectivo: revisión y terminación
404|Contrato-ley
422|Reglamento interior de trabajo
426|Modificación y suspensión colectiva
433|Terminación colectiva y reducción de personal
440|Huelga: concepto y clases
450|Huelga: objetivos, requisitos y terminación
472|Riesgos de trabajo: conceptos
477|Incapacidades e indemnizaciones
487|Derechos, excluyentes y responsabilidad del patrón
500|Muerte por riesgo de trabajo y beneficiarios
504|Obligaciones de prevención y atención médica
509|Comisiones de seguridad e higiene
512-A|Comisiones consultivas y medidas de seguridad y salud
513|Tablas de enfermedades e incapacidades
516|Prescripción
523|Autoridades del trabajo y competencia
530|Procuraduría de la Defensa del Trabajo
537|Servicio Nacional de Empleo
540|Inspección del trabajo
551|Comisión Nacional de los Salarios Mínimos
564|Comisiones consultivas y fijación de salarios mínimos
575|Comisión para el reparto de utilidades
590-A|Centro Federal y centros locales de conciliación
591|Bloque derogado: antiguas juntas de conciliación
604|Competencia de los Tribunales laborales
621|Bloque derogado: juntas y su personal (conserva el 641-A)
648|Representantes de trabajadores y patrones: designación
676|Representantes en las comisiones nacionales
684-A|Conciliación prejudicial: procedimiento
684-F|Los conciliadores
684-K|Selección de conciliadores
685|Principios del proceso y excepciones a la conciliación
689|Partes, capacidad y personalidad
698|Competencia de los Tribunales
707|Impedimentos, excusas y recusaciones
712|Actuación de los Tribunales, días y horas hábiles
733|Términos procesales
739|Notificaciones
753|Exhortos y despachos
761|Incidentes
766|Acumulación
771|Continuación del proceso y caducidad
776|Pruebas: reglas generales
786|Prueba confesional
795|Prueba documental
813|Prueba testimonial
821|Pruebas pericial e inspección
830|Presunciones, instrumental y medios electrónicos
837|Resoluciones laborales y sentencias
849|Bloque derogado: revisión de actos de ejecución
857|Providencias cautelares
865|Bloque derogado: procedimiento ante las juntas
870|Juicio ordinario: demanda y fase escrita
873-E|Juicio ordinario: audiencia preliminar y de juicio
892|Procedimiento especial
897|Conflictos colectivos especiales
899-A|Conflictos de seguridad social
900|Conflictos colectivos de naturaleza económica
920|Procedimiento de huelga
939|Ejecución: reglas generales
950|Embargo
967|Remates
976|Tercerías y preferencia de créditos
982|Procedimientos paraprocesales o voluntarios
992|Sanciones: reglas y multas
1003|Denuncia, delitos y aplicación de sanciones
""".strip().splitlines()


def main():
    arts = json.load(open("lft_articulos.json", encoding="utf-8"))
    pos = {a["numero"]: i for i, a in enumerate(arts)}
    inicios = [(pos[n], t) for n, t in (e.split("|") for e in EPISODIOS)]
    assert inicios[0][0] == 0 and all(a[0] < b[0] for a, b in zip(inicios, inicios[1:])), "inicios desordenados"
    out = ["# Plan de la serie: Ley Federal del Trabajo", "",
           "Texto base: LFT, última reforma DOF 14-05-2026. Los temas son agrupaciones editoriales propias.",
           "«Derogados» se calculó del texto oficial. Los bloques totalmente derogados no se numeran como episodio; "
           "conviene mencionarlos en el episodio contiguo.", "",
           "| Ep. | Artículos | Tema | p. PDF | Derogados |", "|---|---|---|---|---|"]
    ep, total = 0, 0
    for k, (i, tema) in enumerate(inicios):
        j = inicios[k + 1][0] if k + 1 < len(inicios) else len(arts)
        g = arts[i:j]
        total += len(g)
        der = [a["numero"] for a in g if a["estado"] == "derogado"]
        if len(der) == len(g):
            num, texto = "—", "todos"
        else:
            ep += 1
            num, texto = str(ep), ", ".join(der) or "—"
        rango = g[0]["numero"] if len(g) == 1 else f"{g[0]['numero']} a {g[-1]['numero']}"
        out.append(f"| {num} | {rango} | {tema} | {g[0]['pagina_pdf']} | {texto} |")
    assert total == len(arts)
    n_der = sum(a["estado"] == "derogado" for a in arts)
    out += ["", f"Total: {ep} episodios; {len(arts)} artículos (incluidos Bis, Ter y letras), "
            f"de ellos {n_der} derogados."]
    open("plan-serie.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(ep, total, n_der)


if __name__ == "__main__":
    main()
