---
name: write-how-to
description: >-
  Redacta o actualiza un how-to (una tarea, con pasos y capturas) de cualquier
  idioma-país (pt-mz, en-sz) y aplicación, a partir de las capturas de su
  guion, de lo que sabe la persona usuaria y de la documentación de los repos de
  código (docs/users, docs/scope). Texto breve y conciso, sin explicaciones que
  no hagan falta para hacer la tarea.
---

# Skill: Redactar un how-to

## Propósito

Escribir la página de una tarea concreta en el idioma de su carpeta: qué se consigue, los pasos y las capturas. Nada más.

## Documentación del repositorio (leer según afecte)

- Reglas del repo («Un tema, un dueño», datos sensibles, permiso para leer código) e idiomas: `<AGENTS.md>`
- Términos por idioma, reglas de redacción y falsos amigos: `<glossary.md>`
- Modelo **de forma** (cabecera, estructura, formato de imágenes y tablas), no de contenido, idioma ni país: `<pt-mz/how-to/users/create-dgb-user.md>`
- Repos de código, solo lectura: `sirh` en `SIRH_REPO_PATH` y `sirh-customer-portal` en `SIRH_PORTAL_REPO_PATH` (ver `.env`). El de la aplicación de la tarea.
  - `docs/users/`: hechos y reglas por funcionalidad, si ya existe la página.
  - `docs/scope/`: iniciativas de desarrollo. Empieza por `docs/scope/README.md` o `00-documento-alcance.md` y lee solo la iniciativa (`on-*`) de la tarea.
  - Etiquetas de la interfaz: `front/src/app/shell/core/l10n/locales/<pt-MZ|en-SZ>.po` y `back/**/locale/<pt|en>/LC_MESSAGES/django.po`. En los paneles de gestión, las que vienen de Django, tal como salen en las capturas.

## Cuándo usar esta skill

- Hay capturas nuevas de una tarea y falta su how-to.
- Ha cambiado la pantalla, `docs/users` o `docs/scope`, y hay que actualizar un how-to.
- Una tarea ya documentada en un idioma-país existe también en el otro (ver «Casos particulares»).

## Pasos operativos

1. **Reúne las fuentes, en este orden**, y para en cuanto tengas lo necesario:
   1. Las capturas de `<idioma-país>/images/<área>/`, su guion en `captures/scripts/` y la grabación en `captures/recordings/<tarea>.py`: los pasos y lo que se ve.
   2. La sección de `docs/users` que cubre la tarea, si existe.
   3. La iniciativa de `docs/scope` que cubre la tarea, si existe. Está escrita para programadores: traduce los nombres internos a lo que ve la persona, y no afirmes nada que no se vea en staging.
   4. Los `.po` del idioma, solo para la etiqueta exacta de un botón o campo. Busca el texto concreto; no leas el fichero entero.
   5. **Pregunta a la persona usuaria** lo que falte (quién puede hacer la tarea, qué pasa si falta un dato). Conoce la aplicación: su respuesta es fuente válida.
   6. **El código, solo con permiso.** Si ella no lo sabe, pídele autorización antes de buscar en el código y di qué vas a buscar y en qué repo. Sin su «sí», no lo leas.
2. **Crea o edita `<idioma-país>/how-to/<área>/<tarea>.md`**, con el mismo nombre que el guion. El área es la funcionalidad, en inglés (`users`, `permits`, `communications`, `portal`…); si no existe su carpeta, créala.
3. **Cabecera**: `title` en el frontmatter, con verbo en infinitivo o imperativo según el idioma (`Renovar uma licença`, `Renew a permit`). Debajo, comentarios `%`, que no se ven en la página pero sí en el repo y en los ficheros de la web: nada sensible.
   - `Fuente`: las que has usado (staging, la página de `docs/users` o de `docs/scope`, «indicación de la persona usuaria»).
   - `Pantallas` y `Guion de captura`.
4. **Redacta con esta estructura, y solo con ella**:
   - Una o dos frases: qué consigue la tarea y quién la hace.
   - Una nota de requisitos previos (`:::{note}`, con título en el idioma del material), solo si hace falta algo antes (permisos, datos).
   - Pasos numerados, una acción por paso.
   - Una frase con el resultado, si no es evidente.
   - Un aviso (`important` o `warning`, con título en el idioma del material) solo si evita un error real descrito en las fuentes.
5. **Sé breve**:
   - No expliques lo que la captura ya muestra.
   - No expliques el porqué; si hace falta, va en `explanation/`.
   - No añadas consejos, contexto ni casos que no estén en las fuentes.
   - De `docs/scope` y del código, solo lo que cambia lo que hace la persona: no describas cómo funciona por dentro.
   - Si un dato no cabe en una frase corta, sobra o va en otra página.
6. **Formato que funciona en web y PDF**:
   - Imágenes desde la raíz del proyecto: `![Texto alternativo](/images/<área>/<fichero>.png)`.
   - Imágenes y tablas sin sangría, entre dos pasos. El paso siguiente lleva su número real (`3.`), no `1.`.
   - Figuras sin `:label:` ni `:name:` (el how-to se incluye en guías y el nombre se duplicaría).
   - Etiquetas de la interfaz en negrita y tal como se ven en pantalla, aunque mezclen idiomas. Códigos internos que la persona ve (un grupo, un estado) en `código`.
7. **Idioma**, según la carpeta:
   - Términos de la columna del idioma en `glossary.md`, y sus reglas de redacción y falsos amigos.
   - `pt-mz`: ortografía anterior al Acordo de 1990 (salvo al citar una etiqueta de la interfaz), sin formas brasileñas y con doble género al hablar de personas.
   - `en-sz`: no menciones el Portal (Eswatini no lo tiene).
8. **Añade la página al menú** en `<idioma-país>/myst.yml` (`toc`), dentro del título de su área. Si debe tener PDF propio, añade su entrada en `exports`.
9. **Comprueba**, desde `<idioma-país>/`: `uv run jupyter book build --html --pdf` sin avisos. En el PDF (`_build/exports/`), la numeración de los pasos no debe volver a 1.
10. **Pide a la persona usuaria que lo revise** con `uv run jupyter book start` (web en <http://localhost:3000>).

## Casos particulares

- **La tarea ya está documentada en el otro idioma-país**: parte de ese how-to y adáptalo con el glosario. Las capturas salen del staging propio (relanza el guion con la otra clave). Si la pantalla o las reglas difieren entre países, escribe solo lo que vale para este.
- **`docs/users` o `docs/scope` marcan algo como pendiente o fuera de alcance**: no lo pongas en el how-to; avisa a la persona usuaria.
- **La captura no coincide con `docs/users` o `docs/scope`** (un campo de más, una etiqueta distinta, algo que aún no está en staging): manda la pantalla; avisa de la diferencia.
- **Una regla depende de permisos o datos que no ves** y ninguna fuente la aclara: pregunta; si nadie la sabe, no la pongas.
- **Una guía necesita esta tarea**: la incluye con `{include}`; no se copia el texto.

## Anti-patrones

- Introducción de varios párrafos o frases como «Neste guia vamos ver…» → una o dos frases.
- Un paso con varias acciones → divídelo.
- Captura con sangría bajo un paso → en el PDF los pasos vuelven a empezar en 1. Quita la sangría y numera el paso siguiente.
- `../../images/...` → la imagen se rompe al incluir el how-to en una guía. Usa `/images/...`.
- Etiqueta traducida «a mano» que no coincide con la pantalla → cópiala de la captura o del `.po`.
- Datos concretos de staging en el texto (nombres de personas, de utentes, de unidades) → texto genérico.
- Estados o nombres internos de `docs/scope` o del código en el texto (`NOT_APPROVED`, `in_process`) → describe lo que ve la persona.
- Copiar del modelo su contenido o su idioma → el modelo lo es solo por la forma.
- Buscar en el código «por si acaso», o sin haber preguntado antes a la persona usuaria → pregunta primero; el código solo con su permiso.
- Leer `docs/scope` entero → lee el índice y solo la iniciativa de la tarea.

## Checklist rápido

- [ ] Todo lo que afirma se ve en las capturas, está en `docs/users` o `docs/scope`, o lo ha confirmado la persona usuaria.
- [ ] No se ha leído código sin permiso de la persona usuaria.
- [ ] Introducción de una o dos frases; una acción por paso; ninguna explicación que sobre.
- [ ] Términos del glosario y reglas del idioma de la carpeta; etiquetas como en pantalla.
- [ ] Imágenes con `/images/...`, sin sangría y sin nombre de figura.
- [ ] Está en el menú de `<idioma-país>/myst.yml` y se genera sin avisos, con la numeración bien en el PDF.
