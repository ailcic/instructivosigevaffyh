#!/usr/bin/env python3
"""Exporta el manual (docs/) a un documento de Word para la revisión colaborativa.

Uso, desde la raíz del repositorio:

    python3 herramientas/word/exportar_word.py [--salida RUTA.docx]

Arma un único documento con:
  1. instrucciones para el equipo (herramientas/word/introduccion.md);
  2. el registro de la última revisión (investigacion/revision-consejo-*.md, el más reciente);
  3. una tabla con todos los recuadros DECIDIR;
  4. todas las páginas del manual, en el orden de `nav` de mkdocs.yml, cada una con una
     ficha que indica su archivo de origen, su estado y sus fuentes.

Los recuadros de Material for MkDocs (!!! tip, !!! danger, ...) se convierten en párrafos
con estilos propios («Recuadro Sugerencia», «Recuadro DECIDIR», ...), los vínculos entre
páginas en vínculos internos del documento y las capturas se insertan como imágenes.

Requiere pandoc (>= 3) y python-docx.
"""
import argparse
import datetime
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

RAIZ = pathlib.Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs"
SITIO = "https://ailcic.github.io/instructivosigevaffyh/"

# tipo de recuadro de MkDocs -> (estilo de Word, relleno, borde)
RECUADROS = {
    "tip": ("Recuadro Sugerencia", "E8F5E9", "2E7D32"),
    "danger": ("Recuadro DECIDIR", "FDECEA", "C62828"),
    "note": ("Recuadro Pendiente", "ECEFF1", "546E7A"),
    "warning": ("Recuadro Advertencia", "FFF3E0", "E65100"),
    "info": ("Recuadro Info", "E3F2FD", "1565C0"),
    "example": ("Recuadro Info", "E3F2FD", "1565C0"),
}
AZUL = RGBColor(0x1F, 0x3A, 0x5F)


# ------------------------------------------------------------------ utilidades
def slugify(texto, sep="-"):
    """Igual que markdown.extensions.toc.slugify, que usa MkDocs para las anclas."""
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    texto = re.sub(r"[^\w\s-]", "", texto).strip().lower()
    return re.sub(rf"[{sep}\s]+", sep, texto)


def leer_nav():
    """Devuelve [(seccion o None, titulo, ruta relativa a docs)] según mkdocs.yml."""
    lineas = (RAIZ / "mkdocs.yml").read_text(encoding="utf-8").splitlines()
    i = lineas.index("nav:")
    paginas, seccion = [], None
    for linea in lineas[i + 1:]:
        if linea and not linea.startswith(" "):
            break
        m = re.match(r"^(\s*)- (.+?):\s*(\S+\.md)?\s*$", linea)
        if not m:
            continue
        sangria, titulo, ruta = len(m.group(1)), m.group(2), m.group(3)
        if ruta is None:
            seccion = titulo
        else:
            paginas.append((seccion if sangria > 2 else None, titulo, ruta))
            if sangria <= 2:
                seccion = None
    return paginas


def separar_front_matter(texto):
    if not texto.startswith("---\n"):
        return {}, texto
    cab, cuerpo = texto[4:].split("\n---\n", 1)
    meta, clave = {}, None
    for linea in cab.splitlines():
        m = re.match(r"^(\w+):\s*(.*?)\s*(#.*)?$", linea)
        if m:
            clave = m.group(1)
            meta[clave] = m.group(2) or []
        elif clave and linea.strip().startswith("- "):
            meta[clave].append(linea.strip()[2:].strip('"'))
    return meta, cuerpo


# ------------------------------------------------------------------ conversión
class Conversor:
    def __init__(self, paginas):
        self.paginas = paginas
        self.ids = {}         # (ruta, slug) -> id de Word ("" = título de la página)
        self.decidir = []     # (tema, ruta, id de la sección, tiene propuesta)
        for n, (_, _, ruta) in enumerate(paginas, 1):
            self._indexar(ruta, f"p{n:02d}")

    def _indexar(self, ruta, pid):
        _, cuerpo = separar_front_matter((DOCS / ruta).read_text(encoding="utf-8"))
        vistos, m_ = {}, 0
        en_codigo = False
        for linea in cuerpo.splitlines():
            if linea.startswith("```"):
                en_codigo = not en_codigo
            h = None if en_codigo else re.match(r"^(#{1,6}) (.+?)\s*$", linea)
            if not h:
                continue
            if len(h.group(1)) == 1:
                self.ids[(ruta, "")] = pid
                continue
            slug = slugify(h.group(2))
            if slug in vistos:       # MkDocs numera los repetidos: slug_1, slug_2...
                vistos[slug] += 1
                slug = f"{slug}_{vistos[slug]}"
            else:
                vistos[slug] = 0
            m_ += 1
            self.ids[(ruta, slug)] = f"{pid}-h{m_:02d}"
        self.ids.setdefault((ruta, ""), pid)

    # ---- vínculos e imágenes
    def _destino(self, ruta_pagina, destino):
        if re.match(r"^(https?:|mailto:)", destino):
            return destino
        base, _, ancla = destino.partition("#")
        if base:
            objetivo = (DOCS / ruta_pagina).parent.joinpath(base).resolve()
            try:
                rel = objetivo.relative_to(DOCS.resolve()).as_posix()
            except ValueError:
                return destino
        else:
            rel = ruta_pagina
        wid = self.ids.get((rel, ancla)) or self.ids.get((rel, ""))
        if wid:
            return "#" + wid
        print(f"  aviso: vínculo sin destino en {ruta_pagina}: {destino}", file=sys.stderr)
        return SITIO + rel.replace("index.md", "").replace(".md", "/")

    def _vinculos(self, ruta, linea):
        def imagen(m):
            alt, src = m.group(1), m.group(2)
            path = (DOCS / ruta).parent.joinpath(src).resolve()
            return f"![{alt}]({path.as_posix()}){{width=15.5cm}}"

        linea = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", imagen, linea)
        return re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)",
                      lambda m: f"[{m.group(1)}]({self._destino(ruta, m.group(2))})", linea)

    # ---- diagramas mermaid -> texto
    @staticmethod
    def _mermaid(lineas):
        etiquetas = {}
        for l in lineas:
            for nodo, et in re.findall(r"(\w+)\[([^\]]+)\]", l):
                etiquetas[nodo] = et
        flechas = []
        for l in lineas:
            l = re.sub(r"(\w+)\[[^\]]+\]", r"\1", l).strip()
            if "-->" not in l:
                continue
            partes = re.split(r"\s*-->\s*", l)
            for a, b in zip(partes, partes[1:]):
                rot = re.match(r"^\|([^|]*)\|\s*(\w+)$", b)
                b, accion = (rot.group(2), rot.group(1)) if rot else (b, "")
                a = a.split()[-1]
                txt = f"{etiquetas.get(a, a)} → {etiquetas.get(b, b)}"
                flechas.append(txt + (f" ({accion})" if accion else ""))
        return ["::: {custom-style=\"Diagrama\"}",
                "*Diagrama (en el sitio se ve como esquema):*", ""] + \
               [f"{f}  " for f in flechas] + [":::", ""]

    # ---- cuerpo de una página
    def convertir(self, ruta, cuerpo, nivel_extra=0, seccion_actual=None):
        lineas = cuerpo.splitlines()
        salida, i = [], 0
        seccion = seccion_actual or self.ids.get((ruta, ""))
        vistos, n_h = {}, 0
        while i < len(lineas):
            linea = lineas[i]
            # bloques de código (mermaid u otros)
            if linea.startswith("```"):
                fin = next(j for j in range(i + 1, len(lineas)) if lineas[j].startswith("```"))
                bloque = lineas[i + 1:fin]
                salida += self._mermaid(bloque) if "mermaid" in linea else lineas[i:fin + 1]
                i = fin + 1
                continue
            # títulos
            h = re.match(r"^(#{1,6}) (.+?)\s*$", linea)
            if h and nivel_extra == 0:
                nivel = len(h.group(1))
                if nivel == 1:
                    salida.append(f"# {h.group(2)} {{#{self.ids[(ruta, '')]}}}")
                else:
                    slug = slugify(h.group(2))
                    if slug in vistos:
                        vistos[slug] += 1
                        slug = f"{slug}_{vistos[slug]}"
                    else:
                        vistos[slug] = 0
                    seccion = self.ids[(ruta, slug)]
                    salida.append(f"{h.group(1)} {h.group(2)} {{#{seccion}}}")
                i += 1
                continue
            # recuadros !!! y preguntas ???
            a = re.match(r'^(\s*)(!!!|\?\?\?\+?) (\w+)(?: "([^"]*)")?\s*$', linea)
            if a:
                sangria = len(a.group(1))
                j, contenido = i + 1, []
                while j < len(lineas) and (not lineas[j].strip() or
                                           len(lineas[j]) - len(lineas[j].lstrip()) > sangria):
                    contenido.append(lineas[j][sangria + 4:] if lineas[j].strip() else "")
                    j += 1
                while contenido and not contenido[-1]:
                    contenido.pop()
                interior = self.convertir(ruta, "\n".join(contenido), 1, seccion)
                tipo, titulo = a.group(3), a.group(4)
                pre = " " * sangria
                if a.group(2).startswith("???"):          # pregunta frecuente
                    salida += [f'{pre}::: {{custom-style="Pregunta"}}', f"{pre}{titulo}", f"{pre}:::", ""]
                    salida += [pre + l if l else "" for l in interior] + [""]
                else:
                    estilo = RECUADROS.get(tipo, RECUADROS["info"])[0]
                    if tipo == "note" and not (titulo or "").startswith("Pendiente"):
                        estilo = RECUADROS["info"][0]
                    if tipo == "danger" and titulo != "DECIDIR: tema":  # el de muestra del inicio
                        texto = "\n".join(contenido)
                        self.decidir.append((
                            (titulo or "").removeprefix("DECIDIR: "), ruta, seccion,
                            "Criterio propuesto" in texto or "Qué se propone" in texto))
                    salida += [f'{pre}::: {{custom-style="{estilo}"}}',
                               f"{pre}**{titulo or tipo.capitalize()}**", ""]
                    salida += [pre + l if l else "" for l in interior]
                    salida += [f"{pre}:::", "", f'{pre}::: {{custom-style="Separador"}}', f"{pre}&nbsp;",
                               f"{pre}:::", ""]
                i = j
                continue
            # listas de tareas
            linea = re.sub(r"^(\s*)- \[ \] ", r"\1- ☐ ", linea)
            linea = re.sub(r"^(\s*)- \[x\] ", r"\1- ☑ ", linea)
            salida.append(self._vinculos(ruta, linea))
            i += 1
        return salida


def anchos_de_tablas(lineas):
    """Ajusta la fila separadora de cada tabla pipe para que pandoc reparta el ancho
    según el largo medio del contenido de cada columna (pandoc usa la cantidad de guiones)."""
    salida, i = [], 0
    while i < len(lineas):
        if (lineas[i].lstrip().startswith("|") and i + 1 < len(lineas)
                and re.match(r"^\s*\|(\s*:?-+:?\s*\|)+\s*$", lineas[i + 1])):
            j = i + 2
            while j < len(lineas) and lineas[j].lstrip().startswith("|"):
                j += 1
            filas = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lineas[i:j]]
            sep = filas[1]
            datos = [filas[0]] + filas[2:]
            largos = []
            for c in range(len(sep)):
                celdas = [len(re.sub(r"\]\([^)]*\)|[*`\[]", "", f[c])) for f in datos if c < len(f)]
                media = sum(celdas[1:]) / max(1, len(celdas) - 1)  # sin el encabezado
                textos = [re.sub(r"\]\([^)]*\)|[*`\[]", "", f[c]) for f in datos if c < len(f)]
                palabra = min(16, max((len(w) for x in textos for w in x.split()), default=3))
                if any(textos[1:]) and all(re.fullmatch(r"\d*", x) for x in textos[1:]):  # numérica
                    largos.append(8)
                    continue
                if media < 2:            # columna vacía para completar: que tenga lugar
                    media = 30
                largos.append(min(60, max(palabra + 3, media)))
            total = sum(largos)
            nuevo = []
            for c, s in enumerate(sep):
                n = max(3, round(100 * largos[c] / total))
                nuevo.append((":" if s.startswith(":") else "") + "-" * n + (":" if s.endswith(":") else ""))
            salida += [lineas[i], "|" + "|".join(nuevo) + "|"] + lineas[i + 2:j]
            i = j
        else:
            salida.append(lineas[i])
            i += 1
    return salida


def ficha(ruta, meta):
    fuentes = meta.get("fuente") or []
    if isinstance(fuentes, str):
        fuentes = [fuentes]
    verif = meta.get("verificado_contra", "")
    fecha = meta.get("fecha_verificacion", "")
    lineas = [
        '::: {custom-style="Ficha"}',
        f"**Archivo:** `docs/{ruta}` · **Estado:** {meta.get('estado', '—')} · "
        f"**Verificado contra:** {verif or '—'}{f' ({fecha})' if fecha else ''}",
        "",
        "**Fuentes:** " + "; ".join(fuentes),
        ":::",
        "",
    ]
    return lineas


def tabla_decidir(conv, paginas):
    titulos = {ruta: t for _, t, ruta in paginas}
    filas = ["# Decisiones pendientes {#decisiones}", "",
             "## Recuadros DECIDIR de la guía", "",
             f"Hay {len(conv.decidir)} recuadros DECIDIR. Cada uno dice qué dice cada fuente y qué muestra "
             "el sistema. «Con propuesta» indica que el recuadro ya trae un criterio propuesto para "
             "aprobar o corregir. El tema lleva al recuadro.", "",
             "| N.º | Tema | Página | Estado | Decisión del Consejo |",
             "|---:|---|---|---|---|"]
    for n, (tema, ruta, sec, prop) in enumerate(conv.decidir, 1):
        estado = "Con propuesta" if prop else "Sin propuesta"
        tema = tema.replace("|", "/")
        filas.append(f"| {n} | [{tema}](#{sec}) | {titulos[ruta]} | {estado} |  |")
    return filas + [""]


# ------------------------------------------------------------------ Word
# Elementos que, según el esquema de OOXML, van después de los que se insertan acá.
DESPUES_DE_PBDR = {"shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct",
                   "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
                   "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents",
                   "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap",
                   "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"}
DESPUES_DE_SHD = DESPUES_DE_PBDR - {"shd"}
DESPUES_DE_TBLBORDERS = {"shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"}
DESPUES_DE_TCSHD = {"noWrap", "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark",
                    "headers", "cellIns", "cellDel", "cellMerge", "tcPrChange"}


# Orden de los hijos de w:settings (ECMA-376, CT_Settings), hasta donde hace falta.
ORDEN_SETTINGS = """writeProtection view zoom removePersonalInformation removeDateAndTime
doNotDisplayPageBoundaries displayBackgroundShape printPostScriptOverText
printFractionalCharacterWidth printFormsData embedTrueTypeFonts embedSystemFonts saveSubsetFonts
saveFormsData mirrorMargins alignBordersAndEdges bordersDoNotSurroundHeader
bordersDoNotSurroundFooter gutterAtTop hideSpellingErrors hideGrammaticalErrors activeWritingStyle
proofState formsDesign attachedTemplate linkStyles stylePaneFormatFilter stylePaneSortMethod
documentType mailMerge revisionView trackRevisions doNotTrackMoves doNotTrackFormatting
documentProtection autoFormatOverride styleLockTheme styleLockQFSet defaultTabStop
autoHyphenation consecutiveHyphenLimit hyphenationZone doNotHyphenateCaps showEnvelope
summaryLength clickAndTypeStyle defaultTableStyle evenAndOddHeaders bookFoldRevPrinting
bookFoldPrinting bookFoldPrintingSheets drawingGridHorizontalSpacing drawingGridVerticalSpacing
displayHorizontalDrawingGridEvery displayVerticalDrawingGridEvery
doNotUseMarginsForDrawingGridOrigin drawingGridHorizontalOrigin drawingGridVerticalOrigin
doNotShadeFormData noPunctuationKerning characterSpacingControl printTwoOnOne
strictFirstAndLastChars noLineBreaksAfter noLineBreaksBefore savePreviewPicture
doNotValidateAgainstSchema saveInvalidXml ignoreMixedContent alwaysShowPlaceholderText
doNotDemarcateInvalidXml saveXmlDataOnly useXSLTWhenSaving saveThroughXslt showXMLTags
alwaysMergeEmptyNamespace updateFields hdrShapeDefaults footnotePr endnotePr compat docVars
rsids mathPr attachedSchema themeFontLang clrSchemeMapping doNotIncludeSubdocsInStats
doNotAutoCompressPictures forceUpgrade captions readModeInkLockDown smartTagType schemaLibrary
shapeDefaults doNotEmbedSmartTags decimalSymbol listSeparator""".split()


def insertar(padre, elemento, siguientes):
    """Inserta `elemento` antes del primer hijo cuyo nombre esté en `siguientes`."""
    for hijo in padre:
        if hijo.tag.split("}")[-1] in siguientes:
            hijo.addprevious(elemento)
            return
    padre.append(elemento)


def sombrear(ppr, relleno, borde=None):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), relleno)
    if borde:
        bdr = OxmlElement("w:pBdr")
        for lado, grosor in (("top", 4), ("left", 24), ("bottom", 4), ("right", 4)):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), str(grosor))
            e.set(qn("w:space"), "6" if lado != "left" else "8")
            e.set(qn("w:color"), borde if lado == "left" else relleno)
            bdr.append(e)
        insertar(ppr, bdr, DESPUES_DE_PBDR)
    insertar(ppr, shd, DESPUES_DE_SHD)


def plantilla_referencia(destino):
    subprocess.run(["pandoc", "-o", str(destino), "--print-default-data-file", "reference.docx"],
                   check=True)
    doc = Document(destino)
    est = doc.styles
    # idioma y tipografía por defecto
    rpr = est.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    for viejo in rpr.findall(qn("w:lang")):
        rpr.remove(viejo)
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), "es-AR")
    lang.set(qn("w:eastAsia"), "es-AR")
    rpr.append(lang)
    for nombre in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if nombre in [s.name for s in est]:
            s = est[nombre]
            s.font.name, s.font.size = "Calibri", Pt(11)
    for nombre, tam in (("Title", 26), ("Subtitle", 14), ("Heading 1", 18), ("Heading 2", 14),
                        ("Heading 3", 12), ("Heading 4", 11)):
        s = est[nombre]
        s.font.name, s.font.size, s.font.color.rgb = "Calibri", Pt(tam), AZUL
        s.font.bold = nombre.startswith("Heading") or nombre == "Title"
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.space_before = Pt(18 if nombre == "Heading 1" else 12)
        s.paragraph_format.space_after = Pt(6)
    est["Heading 1"].paragraph_format.page_break_before = True
    # estilos de párrafo propios
    nuevos = {RECUADROS[k][0]: RECUADROS[k][1:] for k in RECUADROS}
    nuevos.update({"Ficha": ("F5F5F5", "9E9E9E"), "Diagrama": ("FAFAFA", "9E9E9E")})
    for nombre, (relleno, borde) in nuevos.items():
        s = est.add_style(nombre, WD_STYLE_TYPE.PARAGRAPH)
        s.base_style = est["Normal"]
        s.font.name = "Calibri"
        s.font.size = Pt(9 if nombre == "Ficha" else 10.5)
        if nombre == "Ficha":
            s.font.color.rgb = RGBColor(0x42, 0x42, 0x42)
        pf = s.paragraph_format
        pf.left_indent, pf.right_indent = Cm(0.3), Cm(0.3)
        pf.space_before, pf.space_after = Pt(2), Pt(2)
        pf.keep_with_next = nombre != "Diagrama"
        sombrear(s.element.get_or_add_pPr(), relleno, borde)
    sep = est.add_style("Separador", WD_STYLE_TYPE.PARAGRAPH)
    sep.base_style = est["Normal"]
    sep.font.size = Pt(2)
    sep.paragraph_format.space_before = sep.paragraph_format.space_after = Pt(0)
    sep.paragraph_format.line_spacing = Pt(3)
    p = est.add_style("Pregunta", WD_STYLE_TYPE.PARAGRAPH)
    p.base_style = est["Normal"]
    p.font.bold, p.font.color.rgb = True, AZUL
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(10)
    parte = est.add_style("Parte", WD_STYLE_TYPE.PARAGRAPH)
    parte.base_style = est["Normal"]
    parte.font.size, parte.font.bold, parte.font.color.rgb = Pt(24), True, AZUL
    parte.paragraph_format.page_break_before = True
    parte.paragraph_format.space_before = Pt(120)
    doc.save(destino)


def retocar(ruta_docx, version):
    doc = Document(ruta_docx)
    for sec in doc.sections:
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.left_margin = sec.right_margin = Cm(2.5)
        sec.top_margin = sec.bottom_margin = Cm(2.2)
        pgmar = sec._sectPr.find(qn("w:pgMar"))
        for atributo, valor in (("header", "708"), ("footer", "708"), ("gutter", "0")):
            if pgmar.get(qn(f"w:{atributo}")) is None:
                pgmar.set(qn(f"w:{atributo}"), valor)
        pie = sec.footer.paragraphs[0]
        pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pie.add_run(f"Guía SIGEVA-UNC · versión {version} · copia de trabajo · página ").font.size = Pt(8)
        run = pie.add_run()
        run.font.size = Pt(8)
        for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
            if tipo:
                e = OxmlElement("w:fldChar")
                e.set(qn("w:fldCharType"), tipo)
            else:
                e = OxmlElement("w:instrText")
                e.set(qn("xml:space"), "preserve")
                e.text = texto
            run._r.append(e)
    # listas dentro de recuadros: pandoc les pone estilo de lista; se les copia el fondo
    colores = {v[0]: v[1:] for v in RECUADROS.values()}
    actual = None
    for par in doc.paragraphs:
        nombre = par.style.name
        ppr = par._p.pPr
        es_lista = ppr is not None and ppr.numPr is not None
        if nombre in colores:
            actual = nombre
        elif es_lista and actual:
            relleno, borde = colores[actual]
            sombrear(ppr, relleno, borde)
        else:
            actual = None
    # tablas: bordes finos, encabezado sombreado, ancho total
    for tabla in doc.tables:
        tblpr = tabla._tbl.tblPr
        for viejo in tblpr.findall(qn("w:tblBorders")):
            tblpr.remove(viejo)
        bordes = OxmlElement("w:tblBorders")
        for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), "4")
            e.set(qn("w:space"), "0")
            e.set(qn("w:color"), "B0BEC5")
            bordes.append(e)
        insertar(tblpr, bordes, DESPUES_DE_TBLBORDERS)
        for celda in tabla.rows[0].cells:
            tcpr = celda._tc.get_or_add_tcPr()
            shd = OxmlElement("w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "DCE6F0")
            insertar(tcpr, shd, DESPUES_DE_TCSHD)
        for fila in tabla.rows:
            for celda in fila.cells:
                for par in celda.paragraphs:
                    for run in par.runs:
                        run.font.size = Pt(9.5)
    # ajustes: control de cambios activado y actualizar el índice al abrir
    ajustes = doc.settings.element
    for nombre, valor in (("trackRevisions", None), ("updateFields", "true")):
        if ajustes.find(qn(f"w:{nombre}")) is not None:
            continue
        e = OxmlElement(f"w:{nombre}")
        if valor:
            e.set(qn("w:val"), valor)
        posteriores = set(ORDEN_SETTINGS[ORDEN_SETTINGS.index(nombre) + 1:])
        insertar(ajustes, e, posteriores)
    doc.save(ruta_docx)


# ------------------------------------------------------------------ principal
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--salida", type=pathlib.Path)
    args = ap.parse_args()

    version = re.search(r"^## (\d+\.\d+)", (DOCS / "cambios.md").read_text(encoding="utf-8"), re.M).group(1)
    salida = args.salida or RAIZ / "salidas" / f"guia-sigeva-unc-v{version}-revision.docx"
    salida.parent.mkdir(parents=True, exist_ok=True)

    paginas = leer_nav()
    conv = Conversor(paginas)

    manual, seccion_previa = [], object()
    for seccion, titulo, ruta in paginas:
        if seccion != seccion_previa:
            if seccion:
                manual += ['::: {custom-style="Parte"}', seccion, ":::", ""]
            seccion_previa = seccion
        meta, cuerpo = separar_front_matter((DOCS / ruta).read_text(encoding="utf-8"))
        cuerpo_conv = conv.convertir(ruta, cuerpo)
        h1 = next(k for k, l in enumerate(cuerpo_conv) if l.startswith("# "))
        manual += cuerpo_conv[:h1 + 1] + [""] + ficha(ruta, meta) + cuerpo_conv[h1 + 1:] + [""]

    revisiones = sorted((RAIZ / "investigacion").glob("revision-consejo-*.md"))
    revision = revisiones[-1].read_text(encoding="utf-8").splitlines() if revisiones else []
    # en el registro de revisión, los números de página remiten a la guía: se dejan como texto

    hoy = datetime.date.today().strftime("%d/%m/%Y")
    cabecera = [
        "---",
        "title: \"SIGEVA-UNC: guía para investigadores\"",
        f"subtitle: \"Copia de trabajo para revisión colaborativa · versión {version}\"",
        f"date: \"Generado el {hoy} desde el repositorio del manual\"",
        "lang: es-AR",
        "toc-title: Índice",
        "---",
        "",
    ]
    intro = (RAIZ / "herramientas/word/introduccion.md").read_text(encoding="utf-8").splitlines()
    decisiones = tabla_decidir(conv, paginas)
    # las decisiones generales y acciones del registro de revisión van junto a la tabla
    md = cabecera + intro + [""] + revision + [""] + decisiones + \
        ['::: {custom-style="Parte"}', "La guía", ":::", ""] + manual

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "guia.md").write_text("\n".join(anchos_de_tablas(md)), encoding="utf-8")
        plantilla_referencia(tmp / "referencia.docx")
        subprocess.run(["pandoc", str(tmp / "guia.md"), "-f", "markdown+pipe_tables",
                        "-t", "docx", "--reference-doc", str(tmp / "referencia.docx"),
                        "--toc", "--toc-depth=2", "-o", str(tmp / "guia.docx")],
                       check=True, cwd=DOCS)
        retocar(tmp / "guia.docx", version)
        shutil.copy(tmp / "guia.docx", salida)
    print(f"Listo: {salida} ({len(paginas)} páginas, {len(conv.decidir)} recuadros DECIDIR)")


if __name__ == "__main__":
    main()
