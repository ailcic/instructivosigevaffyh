---
fuente:
  - "SIGEVA-UNC, sistema real (2026-11-08): Precarga de artículos y formularios Nuevo de Artículo, Libro, Parte de libro, Trabajo en evento publicado, Tesis, Demás producciones e Informe técnico"
  - "FCE-UNC, Barrera y Renny (2024), Instructivo para registrar publicaciones en SIGEVA (completo)"
  - "Biblioteca FCE-UNC, Pautas a tener en cuenta al cargar en SIGEVA"
  - "Biblioteca de la Facultad de Odontología, UNC, diap. 5–16"
  - "Manual del Investigador, UBA (7.ª ed.), 3.10.1"
  - "Taller sobre SIGEVA, UNC, 2026-08-06 (diap. 15–17 y grabación) y 2026-08-13 (diap. 3–4, grabación y demostración)"
  - "Guía Banco de Datos de Actividades CyT v4, CONICET (2017), Precarga por DOI/ISSN"
  - "Revisión del Consejo Asesor de Ciencia Abierta, UNC: comentarios al borrador 0.3 (2026-11-23 a 2026-11-30)"
  - "OCA-UNC, García y Spertino, Guía de carga básica del RDU (versión 2025-07), elemento Versión (dc.type)"
  - "Open Policy Finder (Jisc), glosario: Accepted version (consultado 2026-12-02)"
  - "Ley 26.899, art. 5"
verificado_contra: ambos
fecha_verificacion: 2026-11-08
estado: verificado
---

# Publicaciones

Es la sección que más pesa en la mayoría de las evaluaciones y la que más datos pide. Está en **Producciones y servicios › Publicaciones** y tiene siete ítems:

- Artículos publicados en revistas
- Libros
- Partes de libros
- Trabajos en eventos C-T publicados
- Tesis
- Demás producciones C-T publicadas
- Informes técnicos

El sistema ordena la producción por **tipo de documento**, no por fecha ni por importancia. Antes de cargar, fijate en [¿Dónde cargo cada cosa?](donde-cargar.md#publicaciones-y-trabajos) qué tipo corresponde.

## Antes de cargar una publicación

Tené a mano:

- la publicación abierta, o su referencia completa;
- el archivo del **texto completo**, preferentemente en **PDF** y de **35 MB como máximo** (si pesa más, comprimilo);
- el título exacto, los autores en orden con su filiación, el resumen y las palabras clave;
- los identificadores: **DOI**, **ISSN** o e-ISSN de la revista, **ISBN** del libro.

!!! tip "Sugerencia: cómo escribir los datos"
    - **Título** igual al de la versión final, en mayúsculas y minúsculas, sin punto final. El subtítulo, después de dos puntos.
    - **Volumen** en números arábigos: «Año XXI» se carga como 21. Si la revista no indica volumen, dejá el campo vacío.
    - **URL**: la de la página de la revista o la editorial donde está el registro del documento.
    - **Resumen**: el de la publicación, en su idioma, sin agregados. Revisá que al pegarlo no se cuele código HTML.
    - **DOI y URL**: si existen, cargalos siempre.
    - El **archivo adjunto tiene que coincidir** con los datos que cargaste.

## Partes comunes a todos los formularios

Casi todos los ítems comparten estos bloques:

1. **Datos básicos**: título, idioma, editorial, país y ciudad, fecha o año, estado (**Publicado** o **En prensa**), referato, soporte (impreso y/o electrónico; si es electrónico, URL) y, según el tipo, ISSN, ISBN, volumen, número y páginas.
2. **Autores** con su filiación (ver [Autores](campos-comunes.md#autores)).
3. **Áreas del conocimiento** (hasta tres) y **palabras clave** (ver [Palabras clave](campos-comunes.md#palabras-clave)).
4. **Resumen** (*abstract*).
5. **Full text o texto completo**: el archivo, **obligatorio**.
6. **Derecho de exclusión (OPT-OUT)** (ver más abajo).
7. **Guardar**.

### Texto completo

- Si la publicación **está publicada**, adjuntá el **PDF**.
- Si está **en prensa**, el formulario pide un archivo **.zip** que contenga el texto y la **documentación probatoria** de que está en prensa (por ejemplo, la constancia de aceptación de la revista o la editorial). El .zip va en el mismo campo de texto completo, y el formulario tiene un enlace que explica cómo armarlo.
- Un trabajo **enviado pero todavía no evaluado** no se carga. Para los *preprints*, ver [más abajo](#preprints).

En **artículos**, además, hay que elegir el **tipo de archivo**: **Post print** o **Versión final**.

!!! danger "DECIDIR: ¿Post print o Versión final?"
    - **Qué muestra el sistema.** En el formulario de artículo, el campo obligatorio «Tipo de archivo» ofrece solo **Post print** y **Versión final**, sin explicar la diferencia.
    - **Qué significa cada versión.** El **postprint** (también llamado versión aceptada o manuscrito aceptado del autor) es la versión final que preparan los autores: incorpora los cambios de la revisión por pares y fue aceptada para publicación, pero no tiene la diagramación de la revista. La **versión editorial** es la que publica la revista, ya diagramada y corregida. El formulario no aclara a cuál de ellas corresponde «Versión final».
    - **Qué dice cada fuente.** El instructivo de la FCE (Barrera y Renny, 2024) indica **Post print** para lo publicado y **Versión final** (la aceptada) para lo que está en prensa. Las pautas de la Biblioteca de la FCE piden subir la versión final y reservar la posprint para cuando hay acuerdos con terceros. La Biblioteca de Odontología pide la posprint aceptada. La guía de carga del RDU (OCA-UNC, 2025) recuerda que el Sistema Nacional de Repositorios Digitales exige, para artículos y libros, **como mínimo la versión aceptada**, y que la versión editorial solo se incluye si la editorial lo permite.
    - **Criterio propuesto por la revisión del Consejo, a confirmar.** Elegir **Post print** y adjuntar esa versión: cuando la revista no es de acceso abierto, suele ser la única que se puede depositar legalmente, y es la que permite cumplir la Ley 26.899. Al pasar los datos al RDU, el Nodo OCA de cada biblioteca controla el embargo de la revista: si está vigente, publica solo los datos de la obra.

### Derecho de exclusión

El texto completo que cargás puede pasar al repositorio institucional (Ley 26.899 de repositorios y Res. MinCyT 753/16). En **Motivos de exclusión (OPT-OUT)** elegí un motivo **solo si corresponde**: **confidencialidad**, **en vías de obtener un derecho de propiedad industrial** o **acuerdos previos con terceros**. Si no corresponde, dejalo sin seleccionar.

!!! info "Acceso abierto"
    La Ley 26.899 pide que la producción científica financiada con fondos públicos se deposite en el repositorio institucional en un plazo no mayor a **seis meses** desde su publicación. Qué versión de un artículo permite depositar cada revista se puede consultar en [Open Policy Finder](https://openpolicyfinder.jisc.ac.uk/) (antes Sherpa Romeo). Para dudas sobre versiones, embargos, derechos de autor o licencias, consultá a la biblioteca de tu facultad (Nodo OCA).

## Artículos publicados en revistas

1. Presioná **Nuevo**. Se abre la **precarga**.
2. Ingresá el **DOI** del artículo o el **ISSN** de la revista y presioná **Precargar**.
    - Con el **DOI**, el sistema importa los datos del artículo desde Elsevier o Crossref. Si no lo encuentra ahí, busca el mismo artículo ya cargado en SIGEVA por algún coautor.
    - Con el **ISSN**, completa solo los datos de la revista y la editorial.
    - Podés corregir lo que se completó, pero al editarlo se pierde la carga estandarizada.
3. Si no tenés DOI ni ISSN, o preferís cargar a mano, presioná **Omitir**.
4. En **Datos básicos**, buscá la revista con **Buscar por ISSN / e-ISSN** o **Buscar por Nombre**. Queda en **Revista seleccionada** (obligatoria). Si elegiste una revista equivocada, **Limpiar** quita la selección para que busques otra. Si la revista no aparece, cargala a mano (ver abajo).
5. Completá editorial, ciudad, título, idioma, volumen, tomo, número, páginas, fecha de publicación, URL, DOI, **referato** (con o sin) y **estado** (publicado o en prensa).
6. En **Autores**, cargá a todas las personas en orden. En este formulario podés reordenarlas con las flechas de **Mover** y marcar **tu propio nombre** en la columna **Sel.**
7. Seguí con resumen, áreas, palabras clave, texto completo (con su **tipo de archivo**) y derecho de exclusión. **Guardar**.

![Formulario de artículo: autores con las columnas Sel., Orden y Mover, resumen, áreas, palabras clave y texto completo con tipo de archivo](../assets/cv-articulo-autores-texto.png)

Si la revista no aparece en la búsqueda, al pie de la pantalla de búsqueda hay un apartado para ingresarla a mano con su **título** y su **ISSN** (formato `1234-5678`). Queda en **Revista seleccionada**, como si la hubieras encontrado. Lo cargado a mano no queda guardado para la próxima (ver [Instituciones](campos-comunes.md#si-no-aparece)).

!!! tip "Sugerencia"
    - Para completar los datos editoriales de la revista y conocer su política de acceso abierto, podés consultar [Open Policy Finder](https://openpolicyfinder.jisc.ac.uk/).
    - Si la revista tiene el ISSN **en trámite**, omití la precarga y buscala o cargala por nombre.
    - Si el sistema rechaza un ISSN que copiaste bien, revisá el formato: la cantidad de caracteres y el guion.

## Libros

Datos básicos obligatorios: título del libro, **ISBN**, idioma, cantidad de páginas, estado (publicado o en prensa), si tuvo referato, país de edición, editorial, año de publicación y **tu rol** (autor, editor/compilador o revisor; podés marcar más de uno). Opcionales: cantidad de volúmenes o tomos, ciudad, soporte y URL (por ejemplo, la del repositorio). Luego, autores, áreas, palabras clave, resumen y texto completo.

En este formulario, la tabla de autores **no tiene** columnas para mover ni para marcarte.

- Los datos legales (editorial, edición, lugar, ISBN, licencia) suelen estar en la contraportada o en la página de créditos.
- Un libro de actas que **editaste o compilaste** va acá. Tu **ponencia** dentro de ese libro va en Trabajos en eventos C-T publicados.
- El material didáctico no va como libro (ver Demás producciones), salvo que tenga formato de libro con ISBN.

## Partes de libros

Además de los datos del libro (con **ISBN**), se pide:

- el **tipo de parte**: capítulo de libro; artículo de enciclopedia o anuario; entrada de diccionario, glosario o repertorio biográfico; prólogo o prefacio; introducción; epílogo o conclusión; índice analítico; nota al pie;
- el **título de la parte**;
- las **páginas**: la página final es obligatoria solo si está publicada.

Hay un bloque para **compiladores, editores u organizadores** del libro, que se cargan como los autores.

!!! warning "Las ponencias no van como capítulos"
    Aunque una ponencia se haya publicado en un libro, se carga en **Trabajos en eventos C-T publicados**.

## Trabajos en eventos C-T publicados

Son las ponencias que pasaron por un proceso de publicación: actas, libros o números de revista del evento.

- **Datos del trabajo**: tipo de trabajo (**artículo completo**, **artículo breve**, **resumen** u **otro**), título, idioma, tipo de publicación (**libro** o **revista**), título de la revista o del libro, país, ciudad, editorial y año.
- **Datos del evento**: nombre, tipo (conferencia, congreso, simposio, workshop, taller, jornada, exposición, feria, mesa redonda, seminario, encuentro, ronda de negocios u otro), alcance (**nacional** o **internacional**), país y fecha.

Las ponencias **no publicadas** van en [Otros antecedentes](otros.md). Tu participación en el evento (asistente, expositor/a, moderador/a) se carga aparte, en Otros antecedentes › Participación u organización de eventos. No es un duplicado: son dos cosas distintas.

Si lo que se publicó fue solo el **resumen** de la ponencia (por ejemplo, en un libro de resúmenes), se carga acá, con el tipo de trabajo **Resumen**.

### ¿Qué cuenta como ponencia publicada?

!!! danger "DECIDIR: ponencias publicadas en la web o en video"
    - **Qué muestra el sistema.** El formulario pide un **tipo de publicación** que solo puede ser **libro** o **revista**, con su título, editorial, país y ciudad. No contempla otras formas de publicación.
    - **Qué se observa.** Muchos eventos ya no editan actas en libro ni en revista. Publican los trabajos completos en su sitio web o, sobre todo desde la pandemia, difunden las ponencias grabadas en video (por ejemplo, en YouTube). Quien carga no sabe si eso cuenta como publicado.
    - **Qué se propone.** La revisión del Consejo Asesor de Ciencia Abierta (noviembre de 2026) propone considerarlas **publicadas** y cargarlas en Trabajos en eventos C-T publicados, y que quienes evalúan lo tengan en cuenta.
    - **Qué hay que decidir.** Si se adopta ese criterio y qué se completa en tipo de publicación, título y editorial cuando no hay libro ni revista. También dónde van las **diapositivas** de una ponencia o un **resumen extendido** que pide el evento y que no se publica. Una opción es adjuntarlos como texto completo en [Trabajos en eventos C-T no publicados](otros.md#trabajos-en-eventos-c-t-no-publicados).

## Tesis

Tu tesis de grado o de posgrado. Obligatorios: título de la tesis, **nivel educativo** (grado, especialización, maestría, doctorado o posdoctorado), título obtenido, fecha de defensa o aprobación, idioma y texto completo. Además hay bloques para la **institución**, el **director de tesis** y el **co-director**, y opcionales para soporte, URL (por ejemplo, la del Repositorio Digital Universitario), áreas y palabras clave.

!!! note "Pendiente de verificar"
    Según el instructivo de la FCE (2024), si la formación está cargada, la institución puede completarse sola, y el director se busca por apellido y se elige de un listado, que completa el nombre y el CUIL. En una prueba del equipo (noviembre de 2026), la institución **no** se completó sola: hasta aclararlo, cargala a mano. La búsqueda del director no se comprobó.

## Demás producciones C-T publicadas

Para publicaciones que no son artículos, libros, partes de libro, ponencias ni tesis. El **tipo de producción** puede ser:

- traducciones publicadas como artículos en revistas;
- traducciones publicadas como libros o partes de libros;
- **reseñas bibliográficas**;
- **material didáctico sistematizado**;
- **innovación pedagógica**;
- otro.

Obligatorios: tipo de producción, título, idioma, año, país y texto completo. **No se exige ISSN ni ISBN.**

!!! warning "Las reseñas no son artículos"
    Aunque se publiquen en una revista científica, las reseñas van acá.

## Informes técnicos

Son informes producidos para una **institución externa**, en el marco de un convenio o de un servicio (por ejemplo, un diagnóstico encargado por un organismo público). El formulario es de tipo **producción tecnológica**. Pide:

- tipo del informe o memoria;
- tipo y naturaleza de la producción tecnológica;
- disciplina y campo de aplicación;
- tu **porcentaje de participación** en la autoría;
- moneda y **monto percibido**;
- fechas;
- tipo de institución financiadora.

**No** van acá los informes finales de tus becas o proyectos, ni los de adscripciones o becas de extensión: se dan por supuestos en esas actividades.

## Preprints

Un *preprint* (prepublicación) es la versión de un manuscrito que los autores comparten públicamente, por ejemplo en un repositorio, **antes** de la revisión por pares y de su publicación formal en una revista.

!!! danger "DECIDIR: ¿se cargan los preprints?"
    - **Qué muestra el sistema.** El formulario de artículo solo admite el estado **Publicado** o **En prensa**. Ningún tipo de **Demás producciones C-T publicadas** menciona los preprints, aunque existe el tipo «otro».
    - **Qué dice cada fuente.** Este manual indica no cargar un trabajo enviado y todavía no evaluado. La revisión del Consejo Asesor de Ciencia Abierta (noviembre de 2026) señala que el preprint es una práctica reconocida de la ciencia abierta y que, a diferencia de un manuscrito solo enviado, ya es público. Propone que se pueda cargar y que quienes evalúan lo tengan en cuenta.
    - **Qué hay que decidir.** Si este manual recomienda cargar los preprints y dónde (por ejemplo, en Demás producciones C-T publicadas, tipo «otro», indicando que es un preprint y en qué repositorio está), y qué se hace con ese registro cuando el artículo se publica, para no tenerlo dos veces.

## Si la publicación no tiene ISSN ni ISBN

El ISBN es obligatorio en **Libros** y en **Partes de libros**. En **Artículos**, la revista se elige de un listado o se carga a mano. En **Demás producciones** no se pide ISSN ni ISBN.

!!! warning "No inventes un ISSN ni un ISBN"
    Circula la práctica de cargar un número ficticio (todos ceros o todos unos) y aclararlo en el archivo adjunto. No lo hagas: el CV tiene carácter de declaración jurada y el dato sería falso. En su lugar:

    1. Verificá si la publicación tiene ISSN o ISBN: revistas y editoriales casi siempre los tienen, a veces solo en su versión electrónica.
    2. Si no tiene, fijate si corresponde **Demás producciones C-T publicadas**, donde no es obligatorio.
