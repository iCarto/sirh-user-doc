---
name: write-reference
description: >-
  Redacta o actualiza una página de referencia (descripción exacta de la
  aplicación, para consultar) de cualquier idioma-país (pt-mz, en-sz) y
  aplicación: campos de fichas y formularios, estados y ciclos de vida,
  catálogos de los desplegables, roles y permisos, avisos y correos, mensajes
  de la aplicación o glosario para usuarios finales. Cada tipo con su forma
  (tablas para campos y estados), sin pasos ni porqués.
---

# Skill: Redactar una página de referencia

## Propósito

Escribir una página que describe con exactitud una parte de la aplicación para consultarla: qué hay, cómo se llama y qué significa. No enseña a hacer nada (how-to) ni explica el porqué (explicación).

## Documentación del repositorio (leer según afecte)

- Reglas del repo («Un tema, un dueño», datos sensibles, permiso para leer código) e idiomas: `<AGENTS.md>`
- Términos por idioma, conceptos y reglas de redacción: `<glossary.md>`
- Repos de código, solo lectura: `sirh` en `SIRH_REPO_PATH` y `sirh-customer-portal` en `SIRH_PORTAL_REPO_PATH` (ver `.env`).
  - `docs/users/`: hechos y reglas por funcionalidad.
  - `docs/scope/`: iniciativas. Empieza por `docs/scope/README.md` o `00-documento-alcance.md` y lee solo la iniciativa del tema.
  - Etiquetas, valores y mensajes de la interfaz: `front/src/app/shell/core/l10n/locales/<pt-MZ|en-SZ>.po` y `back/**/locale/<pt|en>/LC_MESSAGES/django.po`. Busca el texto concreto; no leas el fichero entero.

## Cuándo usar esta skill

- Hace falta una tabla para consultar (campos, estados, valores, permisos, avisos, mensajes, términos).
- Un how-to o una explicación necesita enlazar un dato largo que no cabe en ellos.
- Ha cambiado la aplicación y una página de referencia ha quedado desfasada.

## Tipos de página y su forma

Un tipo por página. Nombre del fichero en inglés y kebab-case, con el objeto (`<objeto>-fields`, `<objeto>-states`…).

| Tipo | Ejemplo de fichero | Forma |
| --- | --- | --- |
| Campos de una ficha o formulario | `permit-fields.md` | Una tabla por ficha o pestaña, con `##` si hay varias. Columnas: **Campo** (etiqueta como en pantalla), **Descripción**, **Obligatorio**, **Valores o formato** (o enlace al catálogo). Filas en el orden de la pantalla. |
| Estados y ciclo de vida (processo, licença, comunicação…) | `procedure-states.md` | Una tabla: **Estado** (como en pantalla), **Qué significa**, **Pasa a** (estados siguientes), **Quién o qué lo cambia**. Un diagrama de estados solo si hay más de cuatro o con ramas. |
| Catálogo (valores de un desplegable) | `catalogs.md` o `<campo>-values.md` | Una tabla por desplegable, con `##` y el nombre del campo: **Valor** (como en pantalla) y **Descripción** si el valor no se explica solo. Orden de la pantalla. |
| Roles y permisos | `roles.md` | Una tabla de roles: **Rol** (nombre visible y su código, si la persona lo ve, en `código`), **Quién lo tiene**, **Qué puede hacer**. Si hace falta, una matriz: funcionalidades en filas, roles en columnas, ✓ o vacío. |
| Avisos y correos | `notifications.md` | Una tabla: **Aviso** (asunto o texto como llega), **Canal** (correo, notificação en la aplicación, alerta), **Quién lo recibe**, **Cuándo**. Agrupados por perfil de usuario final con `##`. |
| Mensajes de la aplicación | `messages.md` | Una tabla: **Mensaje** (texto exacto), **Cuándo sale**, **Qué hacer**, con enlace al how-to si lo hay. Agrupados por pantalla o tarea. |
| Glosario para usuarios finales | `glossary.md` | Lista de definiciones MyST (término en negrita en su línea y `: definición` debajo), en orden alfabético del idioma. Una o dos frases por término. |

## Pasos operativos

1. **Elige el tipo** de la tabla anterior y el objeto (qué ficha, qué ciclo, qué perfil). Si mezcla dos tipos, son dos páginas.
2. **Reúne las fuentes, en este orden**, y para en cuanto tengas lo necesario:
   1. Capturas de `<idioma-país>/images/` y, si la persona usuaria puede, una grabación o captura nueva de la pantalla (ver `/capture-script`).
   2. La sección de `docs/users` del tema.
   3. La iniciativa de `docs/scope` del tema. Traduce los nombres internos a lo que ve la persona.
   4. Los `.po` del idioma, para el texto exacto de cada etiqueta, valor o mensaje. Busca cadena a cadena.
   5. **Pregunta a la persona usuaria** lo que falte (quién recibe un aviso, quién cambia un estado). Su respuesta es fuente válida.
   6. **El código, solo con permiso**: pide autorización y di qué vas a buscar (un catálogo, una transición, una plantilla de correo) y en qué repo. Sin su «sí», no lo leas.
3. **Crea o edita `<idioma-país>/reference/<fichero>.md`**.
4. **Cabecera**: `title` en el frontmatter, en el idioma del material, con el objeto (`Campos da licença`, `Procedure states`). Debajo, comentarios `%` con `Fuente` y, si se usaron, `Pantallas` (nada sensible).
5. **Redacta**:
   - Una frase: qué recoge la página y en qué aplicación.
   - El contenido con la forma de su tipo.
   - Etiquetas, valores y mensajes tal como se ven en pantalla, aunque mezclen idiomas; sin negrita dentro de las tablas, salvo en la primera columna si ayuda.
   - Descripciones de una frase. Si necesita un porqué, enlaza la explicación; si necesita pasos, enlaza el how-to: `[texto](../how-to/<área>/<tarea>.md)`.
6. **Exactitud antes que completitud**: si un dato no se puede confirmar con las fuentes, no lo pongas y díselo a la persona usuaria. Una fila incompleta se marca con «—», no se inventa.
7. **Idioma**, según la carpeta: términos del glosario y sus reglas; `pt-mz` con ortografía anterior al Acordo de 1990 (salvo en etiquetas citadas), sin formas brasileñas y con doble género; `en-sz` sin Portal.
8. **Añade la página al menú** en `<idioma-país>/myst.yml` (`toc`), bajo un título de referencia en el idioma del material; créalo si no existe.
9. **Comprueba**, desde `<idioma-país>/`: `uv run jupyter book build --html --pdf` sin avisos. Si la página entra en una guía, mira en su PDF que las tablas no se salen de la página.
10. **Pide a la persona usuaria que la revise** con `uv run jupyter book start` (<http://localhost:3000>).

## Casos particulares

- **Glosario para usuarios finales**: sale de `glossary.md` (raíz), solo con los conceptos que ve la persona, sin la columna de sinónimos ni notas de redacción, y en el idioma de la carpeta. Si un término cambia, se cambia primero en `glossary.md`.
- **Un catálogo es muy largo** (más de unas 30 filas): pregunta si se publica entero o solo lo que necesita el perfil.
- **Un valor o estado depende del país**: escribe solo el del idioma-país de la carpeta.
- **Avisos y correos**: el texto del correo puede venir de plantillas del código; solo con permiso. Sin direcciones ni nombres reales de staging.
- **`docs/users` o `docs/scope` marcan algo como pendiente**: no lo pongas; avisa.
- **La pantalla no coincide con la documentación**: manda la pantalla; avisa de la diferencia.

## Anti-patrones

- Prosa larga donde cabe una tabla → tabla con las columnas del tipo.
- Pasos («Para mudar o estado, clique em…») → enlaza el how-to.
- Párrafos de porqué → enlaza o crea la explicación con `/write-explanation`.
- Códigos internos (`NOT_APPROVED`, nombres de modelos o de permisos de Django) como etiqueta → el texto de pantalla; el código solo si la persona lo ve, en `código`.
- Etiqueta traducida «a mano» → cópiala de la captura o del `.po`.
- Varios tipos en una página (campos y estados de la licença) → dos páginas.
- La misma tabla en dos páginas → una sola; las demás enlazan.
- Leer un `.po` entero o buscar en el código sin preguntar → busca la cadena concreta; el código solo con permiso.

## Checklist rápido

- [ ] Un tipo por página, con la forma de su tipo.
- [ ] Etiquetas, valores y mensajes exactos, como en pantalla o en el `.po`.
- [ ] Nada sin confirmar; huecos con «—» y avisados.
- [ ] Sin pasos ni porqués; enlaces al how-to o a la explicación.
- [ ] Términos del glosario y reglas del idioma de la carpeta; sin datos de staging.
- [ ] Está en el `toc` de `<idioma-país>/myst.yml` y se genera sin avisos.
- [ ] No se ha leído código sin permiso.
