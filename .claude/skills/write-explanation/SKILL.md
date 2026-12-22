---
name: write-explanation
description: >-
  Redacta o actualiza una página de explicación (el porqué de un funcionamiento:
  por qué un utilizador no ve un processo, qué relación hay entre licença y
  exploração…) de cualquier idioma-país (pt-mz, en-sz) y aplicación, a partir
  de docs/users, docs/scope, el glosario y lo que sabe la persona usuaria. Sin
  pasos ni capturas de tareas.
---

# Skill: Redactar una explicación

## Propósito

Escribir una página que explica por qué la aplicación funciona como funciona, para que la persona entienda lo que ve. No dice cómo hacer una tarea (eso es un how-to) ni lista datos para consultar (eso es referencia).

## Documentación del repositorio (leer según afecte)

- Reglas del repo («Un tema, un dueño», datos sensibles, permiso para leer código) e idiomas: `<AGENTS.md>`
- Conceptos (sección «Conceptos»), términos por idioma y reglas de redacción: `<glossary.md>`
- How-to relacionados, para enlazarlos: `<idioma-país>/how-to/`
- Repos de código, solo lectura: `sirh` en `SIRH_REPO_PATH` y `sirh-customer-portal` en `SIRH_PORTAL_REPO_PATH` (ver `.env`).
  - `docs/users/`: hechos y reglas por funcionalidad.
  - `docs/scope/`: iniciativas. Empieza por `docs/scope/README.md` o `00-documento-alcance.md` y lee solo la iniciativa del tema.
  - Etiquetas de la interfaz: los `.po` del idioma (`front/src/app/shell/core/l10n/locales/<pt-MZ|en-SZ>.po`, `back/**/locale/<pt|en>/LC_MESSAGES/django.po`). Busca el texto concreto.

## Cuándo usar esta skill

- Un how-to necesita un porqué que no cabe en una frase.
- Las personas usuarias se confunden con un funcionamiento (qué ve cada rol, por qué cambia un estado, por qué caduca algo).
- Una guía necesita contexto para un perfil.

## Pasos operativos

1. **Formula la pregunta** que responde la página, en una frase («¿Por qué un utilizador de una DGB solo ve las explorações de su DGB?»). Si son varias preguntas sin relación, son varias páginas.
2. **Reúne las fuentes, en este orden**, y para en cuanto tengas lo necesario:
   1. La sección «Conceptos» de `glossary.md`.
   2. La sección de `docs/users` sobre el tema.
   3. La iniciativa de `docs/scope` del tema. Está escrita para programadores: traduce los nombres internos a lo que ve la persona.
   4. Los `.po` del idioma, solo para la etiqueta exacta que cites.
   5. **Pregunta a la persona usuaria** lo que falte. Su respuesta es fuente válida.
   6. **El código, solo con permiso**: pide autorización y di qué vas a buscar y en qué repo.
3. **Crea o edita `<idioma-país>/explanation/<tema>.md`**, nombre en inglés y kebab-case (`dgb-visibility`, `permit-and-operation-area`).
4. **Cabecera**: `title` en el frontmatter, en el idioma del material, como tema o pregunta (`Porque é que um utilizador da DGB só vê a sua DGB`, `Permits and operation areas`). Debajo, comentarios `%` con `Fuente` (nada sensible).
5. **Redacta con esta estructura**:
   - Un párrafo que responde la pregunta directamente.
   - Las razones o reglas, de una en una, con `##` si son varias. Prosa breve; una lista solo si son elementos paralelos.
   - Qué consecuencias tiene para la persona (qué ve, qué no puede hacer).
   - Enlaces a los how-to relacionados, con la ruta del fichero: `[Criar um utilizador de uma DGB](../how-to/users/create-dgb-user.md)`.
   - Un diagrama o una captura solo si aclara algo que el texto no puede; las capturas, desde `/images/...`, sin `:label:` ni `:name:`.
6. **Sé breve y no te salgas del tema**:
   - Sin pasos numerados de una tarea: enlaza el how-to.
   - Sin tablas largas de campos, estados o valores: enlaza la referencia.
   - Sin cómo funciona por dentro (base de datos, API, nombres de código): solo lo que explica lo que ve la persona.
   - No afirmes nada que no esté en las fuentes.
7. **Idioma**, según la carpeta: términos del glosario y sus reglas de redacción; `pt-mz` con ortografía anterior al Acordo de 1990 (salvo al citar una etiqueta), sin formas brasileñas y con doble género; `en-sz` sin Portal.
8. **Añade la página al menú** en `<idioma-país>/myst.yml` (`toc`), bajo un título de explicaciones en el idioma del material; créalo si no existe. Sin PDF propio: entra en el PDF de las guías que la incluyan.
9. **Comprueba**, desde `<idioma-país>/`: `uv run jupyter book build --html --pdf` sin avisos (los enlaces rotos salen como aviso).
10. **Pide a la persona usuaria que la revise** con `uv run jupyter book start` (<http://localhost:3000>).

## Casos particulares

- **La explicación se va a incluir en una guía**: no pongas `##` de primer nivel que choquen con los de la guía; usa `###` dentro si hacen falta, o pocos `##`.
- **El funcionamiento difiere entre países**: escribe solo el del idioma-país de la carpeta.
- **`docs/users` o `docs/scope` marcan algo como pendiente**: no lo expliques; avisa.
- **La captura no coincide con la documentación**: manda la pantalla; avisa de la diferencia.

## Anti-patrones

- Página que es un how-to disfrazado («Para isso, clique em…») → pasa los pasos al how-to y enlázalo.
- Copiar el glosario o `docs/users` entero → resume solo lo que responde la pregunta.
- Términos internos (`decentralized_unit` como concepto, `in_process`, nombres de modelos) → lo que ve la persona; un código visible, en `código`.
- Párrafo de introducción genérica («O SIRH é um sistema…») → empieza respondiendo la pregunta.
- Explicar lo mismo en dos páginas → una página por porqué; las demás enlazan.
- Buscar en el código sin preguntar → pregunta primero; el código solo con permiso.

## Checklist rápido

- [ ] La página responde una pregunta, y la responde en el primer párrafo.
- [ ] No hay pasos de tarea ni tablas de referencia; se enlazan.
- [ ] Todo lo que afirma está en las fuentes o lo ha confirmado la persona usuaria.
- [ ] Términos del glosario y reglas del idioma de la carpeta.
- [ ] Está en el `toc` de `<idioma-país>/myst.yml` y se genera sin avisos.
- [ ] No se ha leído código sin permiso.
