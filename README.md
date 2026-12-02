# SIGEVA-UNC: guía para investigadores

Manual de uso de [SIGEVA-UNC](https://sigeva.unc.edu.ar) para docentes-investigadores y becarios de todas las unidades académicas de la Universidad Nacional de Córdoba. Lo elabora la Secretaría de Investigación, Ciencia y Técnica (SeICyT) de la Facultad de Filosofía y Humanidades; el alcance para toda la UNC es una propuesta del Consejo Asesor de Ciencia Abierta de la UNC.

**Sitio publicado:** <https://ailcic.github.io/instructivosigevaffyh/>

## Estado

Versión 0.4: verificada contra el sistema real el 8 de noviembre de 2026 (en solo lectura), con la revisión del Consejo Asesor de Ciencia Abierta de la UNC (noviembre de 2026). Lo que no se pudo comprobar está marcado como pendiente en cada página. Detalle en [`docs/cambios.md`](docs/cambios.md).

Las ambigüedades que el sistema no resuelve están marcadas con recuadros **DECIDIR**, para revisión del Consejo Asesor de Ciencia Abierta de la UNC:

```sh
grep -rn 'DECIDIR' docs
```

## Estructura

- `docs/`: el manual (Markdown, [MkDocs](https://www.mkdocs.org/) con [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)).
- `docs/assets/`: capturas propias del sistema, sin datos personales.
- `investigacion/`: material de trabajo (comparación de manuales, fuentes, registro de la verificación). No se publica en el sitio.
- `CLAUDE.md` y `HANDOFF.md`: reglas de trabajo y contexto del proyecto.

## Ver el sitio en tu computadora

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Y abrí <http://127.0.0.1:8000>.

## Documento de Word para revisión

Para las rondas de revisión colaborativa (por ejemplo, con el Consejo Asesor de Ciencia Abierta), el manual se exporta a un único documento de Word, con control de cambios activado, una tabla de recuadros DECIDIR y el registro de la última revisión (`investigacion/revision-consejo-*.md`):

```sh
python3 herramientas/word/exportar_word.py
```

Queda en `salidas/` (fuera de git). Requiere pandoc 3 y `python-docx`. El repositorio sigue siendo la fuente: lo que se acuerde en el Word se pasa a `docs/` y se vuelve a exportar.

## Publicación

Cada cambio que llega a `main` se publica solo en GitHub Pages (ver [`.github/workflows/publicar.yml`](.github/workflows/publicar.yml)). Las secciones en redacción se trabajan en ramas `borrador/*` y se integran con un pull request.

## Licencia

El manual (texto y capturas) se publica bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Ver [`LICENSE`](LICENSE). Los nombres, marcas y logotipos de la UNC y del CONICET que aparecen en las capturas no quedan alcanzados por esta licencia.

## Correcciones

Si algo del manual no coincide con lo que ves en SIGEVA-UNC, vale la pantalla: abrí un *issue* en este repositorio o escribí a la SeICyT de la FFyH.
