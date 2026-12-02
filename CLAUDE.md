# CLAUDE.md — Manual de SIGEVA para investigadores de la UNC

Proyecto de la Secretaría de Investigación, Ciencia y Técnica (SeICyT) de la Facultad de Filosofía y Humanidades (FFyH), UNC. **Alcance: toda la UNC** (decidido el 2026-12-02, a propuesta del Consejo Asesor de Ciencia Abierta): la guía no presupone una facultad; los criterios propios de una unidad académica se presentan como ejemplo o como variante.

## Objetivo del proyecto
Producir un manual de uso de SIGEVA (instalación de la Universidad Nacional de Córdoba) más amigable que el vigente, en formato de documentación versionable (MkDocs / Material for MkDocs o similar). El punto de partida es actualizar el *Manual del Usuario del Banco de Datos* de la UNC (2011) al menos al nivel de cobertura del *Manual del Investigador* de la UBA (7.ª edición), e ir agregando sugerencias propias a lo largo del proyecto.

Contexto completo, hallazgos y plan: ver `HANDOFF.md`. Comparación de los tres manuales base: `investigacion/comparacion-manuales.md`. Fuentes y estado de verificación: `investigacion/fuentes.md`.

## Alcance de la versión 1
Banco de datos (CV), sincronización con SIGEVA-CONICET y CVar, y los trámites que la UNC y sus unidades académicas canalizan por SIGEVA (a confirmar cuáles contra el sistema real y los instructivos de cada área). La postulación completa de proyectos como director queda fuera de la v1.

## Audiencia
Docentes-investigadores y becarios de todas las unidades académicas de la UNC que cargan su CV en SIGEVA-UNC (https://sigeva.unc.edu.ar). Nivel técnico variable; el manual debe poder usarse sin conocer el sistema.

## Reglas de trabajo (importantes)
1. **No afirmar nada sobre el sistema que no esté verificado.** Cada página del manual debe indicar en su front matter: `fuente`, `verificado_contra` (manual / sistema real / ambos) y `fecha_verificacion`. Lo que solo proviene de un manual viejo se marca como `pendiente_verificar`.
2. **No copiar texto ni capturas de los manuales fuente.** Redactar texto propio. Las capturas deben ser propias, tomadas del sistema real, sin datos personales. Motivo: licencias (ver "Licencias" abajo) y calidad.
3. **Citar fuentes** cuando se tome una estructura o un dato de un manual (referencia a la sección, no transcripción). **Una vez verificada una instrucción contra el sistema real, se quita la referencia a la fuente del texto visible** (menciones en línea y sección «Fuentes» al pie); la trazabilidad queda solo en el campo `fuente` del front matter, al que se suma `"SIGEVA-UNC, sistema real (AAAA-MM-DD)"` (decidido el 2026-11-08).
4. **Separar hechos de sugerencias.** Las sugerencias propias del proyecto (buenas prácticas, advertencias, flujos recomendados) van marcadas como tales y no se presentan como comportamiento oficial del sistema. Las recomendaciones de otras áreas de la UNC (antes «Criterio de otras áreas de la UNC») se presentan como `!!! tip "Sugerencia"`, sin atribución en el texto visible.
4bis. **Ambigüedades: «DECIDIR».** Cuando las fuentes discrepan y el sistema real no lo resuelve (o lo resuelve en contra de alguna práctica difundida), se marca con un recuadro `!!! danger "DECIDIR: <tema>"` que sí nombra las fuentes en conflicto y lo que muestra el sistema. Lo revisa el Consejo Asesor de Ciencia Abierta de la UNC. Para listarlos: `grep -rn 'DECIDIR' docs`. **Cierre (decidido el 2026-12-02, por ahora):** alcanza el acuerdo expreso de una integrante del Consejo con el criterio propuesto. Al cerrarlo, el recuadro se reemplaza por el criterio (como texto o `Sugerencia`) y se deja constancia en `investigacion/bitacora.md` y en `docs/cambios.md`.
5. **Idioma:** español rioplatense. Tratamiento: **vos** (decidido el 2026-09-30).
6. **Aviso de honestidad heredado:** un relevamiento previo de manuales de ~30 universidades quedó **descartado** por no estar respaldado (ver `HANDOFF.md`, sección 2). No usarlo como fuente. Todo relevamiento nuevo debe abrir y leer cada documento citado. `investigacion/pistas-relevamiento-no-verificado.md` es solo una lista de enlaces a comprobar: nada de su contenido se cita sin abrir el documento original.
7. **Verificación contra el sistema real:** se navega https://sigeva.unc.edu.ar con la sesión del usuario en **solo lectura** (no guardar, modificar, borrar, compartir ni importar). No se registran datos personales en notas ni capturas.

## Estructura del repo
```
.
├── CLAUDE.md
├── HANDOFF.md
├── mkdocs.yml
├── docs/
│   ├── index.md
│   ├── primeros-pasos/
│   ├── cv/                 # carga del banco de datos, una página por sección
│   ├── sincronizacion/
│   ├── proyectos-y-tramites/
│   ├── assets/             # capturas propias
│   ├── faq.md
│   ├── glosario.md
│   └── cambios.md          # registro de versiones del manual
└── investigacion/          # material de trabajo, no se publica
    ├── bitacora.md         # pedidos, decisiones y resultados, en orden cronológico
    ├── comparacion-manuales.md
    ├── fuentes.md
    ├── pistas-relevamiento-no-verificado.md
    └── fuentes-pdf/        # PDF de terceros, fuera de git
```

## Convenciones de versionado
- Versión del manual con SemVer adaptado: `MAYOR.MENOR` (mayor = cambia estructura; menor = correcciones/ampliaciones).
- Cada release registra en `docs/cambios.md` qué se verificó contra el sistema y cuándo.
- Ramas: `main` (publicable), `borrador/*` (secciones en redacción).

## Licencias
- La guía CONICET v4 declara en su portada que no admite uso comercial de la obra ni de derivadas, y que su distribución debe hacerse con licencia igual. El pie del portal SIGEVA del CONICET dice contenidos bajo CC Reconocimiento 2.5 Argentina. Hay una discrepancia a aclarar.
- No se conoce la licencia del manual de la UBA ni del de la UNC.
- El instructivo de publicaciones de la Biblioteca FCE-UNC (Barrera y Renny, 2024) es CC BY-NC 4.0. Los demás instructivos y presentaciones de áreas de la UNC no declaran licencia. Criterio de armonización entre fuentes: `investigacion/armonizacion.md`.
- **Decidido (2026-11-08, ratificado el 2026-12-02 ante una propuesta de excluir el uso comercial): el manual se publica bajo CC BY-SA 4.0** (`LICENSE`, pie del sitio y sección «Licencia» de `docs/index.md`). Alcanza al texto, que es de redacción propia, y a las capturas propias; no a las marcas y logotipos de la UNC y del CONICET que aparecen en ellas. Se siguen declarando las fuentes consultadas. Por eso sigue vigente la regla 2: no copiar texto ni capturas de las fuentes, cuyas licencias (por ejemplo, la NC de la guía CONICET v4 y de la FCE) serían incompatibles con CC BY-SA.
