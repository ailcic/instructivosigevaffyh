# Bitácora del proyecto

Registro cronológico de pedidos, decisiones y resultados de las sesiones de trabajo con Claude Code. Sirve para retomar el proyecto sin depender del historial de la consola.

- Los pedidos del responsable del proyecto se citan textualmente («…»).
- No se registran datos personales ni contenido del CV usado para relevar el sistema. A quienes integran el Consejo se los menciona por el número de su comentario, no por su nombre.
- Las entradas anteriores (2026-09-30 a 2026-11-08) están en la rama `borrador/v0.1` (`investigacion/bitacora.md`), que no se fusionó a `main`. El resumen de esas etapas está en `HANDOFF.md` y en `docs/cambios.md`.

---

## 2026-12-02 — Revisión del Consejo Asesor de Ciencia Abierta (versión 0.4)

### 1. Incorporar los comentarios y generar un Word para el equipo

> «el archivo @"Reglamento SECYT .docx" incluye comentarios que hizo parte del equipo del consejo asesor de ciencia abierta sobre la redacción del manual de procedimientos o documentación de uso de SIGEVA-UNC; vamos a tomar esas sugerencias y actualizar el contenido. Luego vamos a generar un documento de word que pueda ser compartido con todo el equipo para poder trabajar de manera colaborativa en el manual que luego pase al sitio estilo documentación»

- **Punto de partida.** El `main` local estaba en la estructura inicial (`040f94f`). Se actualizó a `origin/main` (versión 0.3, publicada) y se trabajó en la rama `borrador/comentarios-consejo`.
- **El documento tiene dos partes.** La primera comenta el art. 43 del Reglamento de subsidios de la SECyT (depósito en el RDU): no es parte de la guía y no se aplicó. La segunda tiene 35 comentarios y 3 cambios con control de cambios sobre la guía: se aplicaron todos o se registró por qué no. Detalle, comentario por comentario: [`revision-consejo-2026-11.md`](revision-consejo-2026-11.md).
- **Fuentes nuevas abiertas y leídas** (ver `fuentes.md`): guía de carga del RDU (OCA-UNC, 2025), preguntas frecuentes de una convocatoria del CONICET (2018) y glosario de Open Policy Finder. El PDF citado como «instructivo de la UNR» es una copia de la guía v4 del CONICET, ya fuente del manual.
- **Revisión de capturas propias.** Las del 8/11/2026 muestran el nombre de la persona usuaria arriba a la derecha, junto al logo: se agregó como sugerencia en Autores.
- **Word para la revisión colaborativa.** Nuevo `herramientas/word/exportar_word.py`: exporta toda la guía, más las instrucciones para el equipo, el registro de la revisión y una tabla de los DECIDIR, a `salidas/guia-sigeva-unc-v0.4-revision.docx` (fuera de git). Se abre con control de cambios activado. El repositorio sigue siendo la fuente.
- `Reglamento SECYT .docx` queda sin seguimiento en git: tiene nombres y comentarios internos.

### 2. Decisiones sobre licencia, alcance y cierre de los DECIDIR

> «1. por ahora queda esa licencia; el alcance es para toda la UNC, a propuesta del Consejo Asesor de Ciencia Abierta. 4 por ahora se puede cerrar los DECIDIR, dejar la constancia en la bitácora.»

- **Licencia (D1):** se mantiene CC BY-SA 4.0, por ahora. No se aplica la propuesta del comentario 2 de excluir el uso comercial.
- **Alcance (D3):** la guía es para **toda la UNC**, a propuesta del Consejo. La sigue elaborando la SeICyT de la FFyH. Cambios:
    - Inicio: a quién está dirigida y contactos por área (unidad académica o SeCyT-UNC, según quién abra la convocatoria).
    - Cargos: el criterio sobre adscripciones deja de ser «para la FFyH» y distingue según cómo define la figura cada unidad académica.
    - Proyectos y trámites: la sección «Trámites de la FFyH» pasa a «Qué trámites se hacen por SIGEVA en cada unidad académica».
    - Ejemplos con la FFyH: se conservan como ejemplos, con el nombre completo de la facultad.
    - `CLAUDE.md`, `HANDOFF.md`, `README.md` y la descripción del sitio.
- **Cierre de los DECIDIR (D4):** por ahora alcanza el acuerdo expreso de una integrante del Consejo con el criterio propuesto. Regla agregada a `CLAUDE.md` (4bis). Quedan cerrados con esta constancia:

| DECIDIR | Página | Acuerdo | Criterio adoptado |
|---|---|---|---|
| Extensión con financiamiento | Antecedentes | Comentario 31 («Acuerdo con lo propuesto») | El subsidio va en Financiamiento CyT y la actividad, además, en Extensión, indicando la fuente. Pasa a `Sugerencia` |
| Publicaciones sin ISSN ni ISBN | Publicaciones | Comentario 35 («Acuerdo con lo propuesto en la Guía. Sacaría el punto c)») | No cargar números ficticios; verificar si existe el identificador o usar Demás producciones C-T publicadas. Pasa a advertencia, sin el tercer paso (consultar a soporte) |

- **Uso de inteligencia artificial (D2):** sigue abierta.

### Asuntos que requieren decisión o gestión del responsable

1. **D2:** si la guía declara el uso de herramientas de IA en la redacción.
2. **Otros DECIDIR con propuesta de una integrante del Consejo.** En estos el comentario no aprueba un criterio previo: lo propone. **Decidido: por ahora quedan abiertos** («por ahora no los cerramos»):
    - avance de una carrera en curso (comentario 27);
    - Post print o Versión final (comentario 32);
    - ciencia ciudadana (comentario 31);
    - diplomaturas (comentario 28; falta la referencia de la SAA).
3. **Acciones A1 a A9** de [`revision-consejo-2026-11.md`](revision-consejo-2026-11.md). La más urgente es pedir a la Prosecretaría de Informática una cuenta de prueba (A1).
4. **Commit y pull request** de `borrador/comentarios-consejo` cuando se revise la rama.
