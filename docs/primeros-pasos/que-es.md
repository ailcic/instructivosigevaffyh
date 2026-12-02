---
fuente:
  - "SIGEVA-UNC, sistema real (2026-11-08): pantallas de ingreso y de roles, Compartir formularios y Convocatorias vigentes"
  - "Manual del Investigador, UBA (7.ª ed.), 1 y 3.1"
  - "FAUD-UNC (2025), Instructivo de carga, introducción"
  - "Taller sobre SIGEVA, UNC, 2026-08-06 (diap. 2 y grabación) y 2026-08-13 (diap. 13 y grabación)"
  - "FCM-UNC (2022), Instructivo para generar Ficha Docente"
  - "Revisión del Consejo Asesor de Ciencia Abierta, UNC: comentarios al borrador 0.3 (2026-11-23 a 2026-11-30)"
verificado_contra: ambos
fecha_verificacion: 2026-11-08
estado: verificado
---

# Qué es SIGEVA y cómo se relaciona con CONICET, CVar y CONEAU

Al terminar esta página vas a saber para qué sirve SIGEVA-UNC, en qué se diferencia de otros sistemas parecidos y por qué conviene tenerlo al día.

## Qué es

SIGEVA (**Sistema Integral de Gestión y Evaluación**) es una aplicación web desarrollada por el CONICET y usada por distintas universidades. Cada universidad tiene su propia **instalación**, con su propia dirección, sus usuarios y sus datos. La de la UNC es <https://sigeva.unc.edu.ar>.

En la UNC, SIGEVA cumple dos funciones, que corresponden a dos roles (ver [Roles](roles.md)):

- **Banco de datos.** Es tu currículum académico estructurado: datos personales, formación, cargos, antecedentes, producciones y otros antecedentes. Lo podés actualizar en cualquier momento del año, haya o no convocatorias abiertas.
- **Gestión de trámites.** Por SIGEVA se canalizan convocatorias de la universidad, como concursos docentes, evaluaciones docentes, informes (por ejemplo, de becas o de actividad docente) y convocatorias de becas y proyectos. Al momento de realizar una presentación, el sistema recupera la información que cargaste previamente en tu banco de datos.

!!! tip "Sugerencia"
    Antes de cargar tus antecedentes, reuní la documentación que los respalda, en papel o en digital. Si vas a importar datos de otro sistema (por ejemplo, SIGEVA-CONICET), tené a mano tu usuario y tu contraseña de ese sistema. Más detalle en [Antes de empezar a cargar](antes-de-empezar.md).

## SIGEVA-UNC no es SIGEVA-CONICET

Son sistemas distintos. Cada uno pide su propio usuario y contraseña, y los datos **no pasan solos** de uno al otro. Lo mismo ocurre con CVar (el registro de CV del Ministerio de Ciencia) y con CONEAU Global.

```mermaid
flowchart LR
    A[SIGEVA-UNC] -->|compartir / importar| B[SIGEVA-CONICET]
    B -->|compartir / importar| C[CVar]
    C --> D[CONEAU Global]
    B -->|compartir / importar| E[SIGEVA de otra universidad]
```

Desde SIGEVA-UNC, el único sistema con el que se pueden compartir datos es **SIGEVA-CONICET**. A los demás se llega en cadena, en ese orden. El proceso, y lo que todavía no se verificó en los otros sistemas, se explica en [Sincronizar datos](../sincronizacion/index.md).

!!! tip "Sugerencia"
    Una de las consultas más frecuentes al soporte es la de quien ingresa a un sistema esperando ver los datos que cargó en otro. Antes de empezar, fijate en qué sistema pide la convocatoria que hagas el trámite.

## Por qué conviene tenerlo al día

- Cada antecedente que cargás hoy se reutiliza en presentaciones futuras sin volver a escribirlo.
- Las convocatorias toman la trayectoria directamente del banco, tal como está en el momento en que te presentás (ver [Proyectos y trámites](../proyectos-y-tramites/index.md)).
- La universidad usa esta información para sus propias evaluaciones institucionales.
- Algunas evaluaciones toman directamente lo que tenés cargado. Por ejemplo, las evaluaciones intermedias obligatorias de los proyectos Consolidar de la SeCyT-UNC consideran las publicaciones, presentaciones y antecedentes cargados en el sistema.

!!! tip "Sugerencia"
    Mantené tu CV actualizado de manera permanente, en lugar de completarlo únicamente cuando necesitás presentarte a una convocatoria. Si no podés registrar cada novedad en el momento en que se produce, anotala y reservá un momento fijo para incorporarla al sistema (por ejemplo, una vez al mes).
