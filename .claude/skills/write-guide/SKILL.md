---
name: write-guide
description: >-
  Compone o actualiza una guía final para un perfil de usuario final (un rol de
  SIRH, utentes del Portal…), de cualquier idioma-país (pt-mz, en-sz) y
  aplicación: reúne con {include} los how-to y explicaciones que ya existen,
  añade solo el texto de enlace y crea su PDF en myst.yml. No redacta tareas ni
  explicaciones nuevas.
---

# Skill: Componer una guía final

## Propósito

Montar, para un perfil de usuario final, una página que reúne en orden los how-to y explicaciones que necesita, con su PDF propio. La guía compone; no redacta contenido de tareas ni de porqués.

## Documentación del repositorio (leer según afecte)

- Regla «Un tema, un dueño», idiomas y estructura: `<AGENTS.md>`
- Perfiles, roles y términos por idioma: `<glossary.md>`
- Páginas que se pueden incluir: `<idioma-país>/how-to/` y `<idioma-país>/explanation/`; roles, si ya existe la página, en `<idioma-país>/reference/`
- Menú y PDF: `<idioma-país>/myst.yml` (`toc` y `exports`); modelo de entrada de PDF: la de `<pt-mz/myst.yml>`
- Repos de código, solo lectura: `sirh` en `SIRH_REPO_PATH` y `sirh-customer-portal` en `SIRH_PORTAL_REPO_PATH` (ver `.env`).
  - `docs/users/`: qué hace cada rol, por funcionalidad.
  - `docs/scope/`: iniciativas. Empieza por `docs/scope/README.md` o `00-documento-alcance.md` y lee solo la iniciativa que afecte al perfil.

## Cuándo usar esta skill

- Un perfil de usuario final necesita un manual propio (web y PDF).
- Se ha escrito un how-to o una explicación nueva que ese perfil necesita.
- Una guía tiene que reordenarse o cambiar de perfil.

## Pasos operativos

1. **Define el perfil**: quién es (rol, aplicación) y qué hace en ella. Fuentes, en este orden, y para en cuanto lo tengas:
   1. Los how-to y explicaciones del idioma-país, y la página de roles de `reference/` si existe.
   2. La sección de `docs/users` sobre ese rol.
   3. La iniciativa de `docs/scope` que lo cubra, si hace falta.
   4. **Pregunta a la persona usuaria** qué tareas hace ese perfil y en qué orden. Su respuesta es fuente válida.
   5. **El código, solo con permiso**: pide autorización y di qué vas a buscar y en qué repo.
2. **Lista las páginas** que necesita el perfil, en el orden en que trabaja (de entrar en la aplicación a las tareas menos frecuentes). Si falta un how-to o una explicación, **no lo escribas en la guía**: díselo a la persona usuaria y propón `/write-how-to` o `/write-explanation`.
3. **Crea o edita `<idioma-país>/guides/<perfil>.md`**, nombre en inglés y kebab-case (`dgb-user`, `water-user`, `user-manager`).
4. **Cabecera**: `title` en el frontmatter, en el idioma del material, con el perfil (`Guia do utilizador da DGB`, `JRBA user guide`). Debajo, comentarios `%` (se ven en el repo y en los ficheros de la web: nada sensible):
   - `Perfil`: rol y aplicación.
   - `Fuente`: las usadas para elegir las páginas.
5. **Redacta solo el texto de enlace**:
   - Una o dos frases: para quién es la guía y qué cubre.
   - Por cada página incluida, un título `##` propio y debajo el `{include}`. La página incluida no aporta su título: sin `##`, su texto queda sin encabezado.
   - Como mucho, una frase de transición entre secciones, si el orden no se entiende solo.

   ````markdown
   ## Criar um utilizador de uma DGB

   ```{include} ../how-to/users/create-dgb-user.md
   ```
   ````

   El `##` repite el `title` de la página incluida, salvo que en la guía se entienda mejor otro.
6. **Añade la guía al menú** en `<idioma-país>/myst.yml` (`toc`), bajo un título de guías en el idioma del material; créalo si no existe.
7. **Añade su PDF** en `exports` de `<idioma-país>/myst.yml`:

   ```yaml
   - id: pdf-<perfil>
     format: typst
     template: templates/sirh-book
     output: _build/exports/<perfil>.pdf
     articles:
       - guides/<perfil>.md
   ```

   - Si el proyecto no tiene `templates/sirh-book` (hoy, `en-sz`), pregunta antes de copiarla desde `pt-mz/templates/`.
   - Si en `exports` hay un PDF provisional de un how-to (comentario «mientras no hay guías»), pregunta si se quita.
8. **Comprueba**, desde `<idioma-país>/`: `uv run jupyter book build --html --pdf` sin avisos. En el PDF (`_build/exports/<perfil>.pdf`), cada sección tiene su título y los pasos no vuelven a 1.
9. **Pide a la persona usuaria que la revise** con `uv run jupyter book start` (<http://localhost:3000>).

## Casos particulares

- **Una tarea vale para varios perfiles**: cada guía la incluye; el how-to sigue siendo uno.
- **Un how-to dice algo que no vale para este perfil**: no lo corrijas en la guía. Avisa; si hace falta, el how-to se divide o se ajusta con `/write-how-to`.
- **Hace falta una explicación breve que no existe**: escríbela con `/write-explanation` e inclúyela; no la redactes dentro de la guía.
- **El perfil usa dos aplicaciones** (SIRH y Portal): una guía, con una sección `##` por aplicación y los `{include}` debajo con `###`.
- **`en-sz`**: no hay Portal; no hay guías de utentes del Portal.

## Anti-patrones

- Pegar el texto de un how-to en la guía → `{include}`; si cambia la tarea, se actualiza un solo sitio.
- `{include}` sin `##` encima → la sección sale sin título en la web y en el PDF.
- Párrafos propios que explican el porqué o añaden pasos → van en `explanation/` o en el how-to.
- Una guía «para todos» → una guía por perfil.
- Ruta del `{include}` desde la raíz (`/how-to/...`) → relativa a la guía: `../how-to/...`.
- Guía sin entrada en `exports` → no tiene PDF.
- Buscar en el código sin preguntar → pregunta primero; el código solo con permiso.

## Checklist rápido

- [ ] El perfil está claro en el título y en la introducción.
- [ ] Todo el contenido de tareas y porqués llega por `{include}`; el texto propio es solo de enlace.
- [ ] Cada `{include}` tiene encima su `##`.
- [ ] Términos del glosario y reglas del idioma de la carpeta.
- [ ] Está en `toc` y en `exports` de `<idioma-país>/myst.yml`.
- [ ] Se genera sin avisos; el PDF tiene los títulos y la numeración bien.
- [ ] No se ha leído código sin permiso.
