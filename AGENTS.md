# Materiales de ayuda de SIRH y de la Oficina Virtual

Este repositorio contiene los materiales de ayuda para usuarios de SIRH y de la Oficina Virtual (en portugués, Portal do Utente): how-to, páginas de explicación, referencia y guías finales. Se publican como web y PDF.

**Estado: en montaje.** Mientras se monta, las decisiones están en el plan de trabajo «Flujo de trabajo para los materiales de ayuda de SIRH». Si algo no está ni aquí ni en el plan, pregunta antes de decidir.

## Reglas que siempre se cumplen

- **Los repos de código son de solo lectura.** En los clones de `sirh` y `sirh-customer-portal` no hagas nunca commit ni push, no cambies de rama y no modifiques ningún fichero, aunque la persona usuaria tenga permisos de escritura. Si hace falta actualizar un clon, pídele que lo haga ella.
- **Leer código, solo con permiso.** Buscar en el código de esos repos gasta muchos tokens. Antes, pide autorización a la persona usuaria y di qué vas a buscar y en qué repo. No hace falta permiso para su carpeta `docs/` ni para buscar una etiqueta concreta en los `.po`.
- **En este repo no se sube nada a `main` sin una orden explícita.** Se trabaja en una rama; `main` se publica en la web, que es pública.
- **Los mensajes de commit van siempre en inglés**, aunque la conversación sea en español.
- **Sin datos sensibles.** Los textos no mencionan datos concretos de staging (nombres, NUIT, correos, teléfonos). Las capturas tapan esos datos o usan datos de ejemplo propios.
- **Un tema, un dueño.** Cada tarea se explica en un único how-to; las guías finales lo incluyen con `{include}`, nunca lo copian. Si cambia el funcionamiento de una tarea, se actualiza su how-to y no una copia.

## Cómo hablar con la persona usuaria

- En español, salvo que pida otro idioma.
- Tono claro y descriptivo: explica qué cambia y por qué, pensando en alguien que no programa. Evita la jerga técnica; si un término técnico es inevitable, explícalo en una frase.
- Si usas una sigla, incluye su significado la primera vez en la conversación.
- Usa un español correcto; pretéritos irregulares; no inventar formas como «abstraíste».
- Al terminar cualquier respuesta en la que hayas creado, modificado o borrado archivos, cierra con una sección **Archivos modificados**: un archivo por línea, como enlace clicable relativo a la raíz del repo, indicando si es nuevo, modificado o borrado, con una frase breve sobre qué cambió.

## Idiomas

Claves de idioma y país aceptadas. Son las de los catálogos de traducción de los repos de código (`pt-MZ.po`, `en-SZ.po`), en minúsculas; no se inventan claves nuevas. Cada clave es la carpeta de sus materiales y el prefijo de sus variables en `.env` (`PT_MZ_`, `EN_SZ_`).

- `pt-mz`: materiales de Mozambique, en portugués (SIRH y Portal do Utente).
- `en-sz`: materiales de Eswatini, en inglés (solo SIRH; Eswatini no tiene Portal todavía).

Una clave nueva se añade en `captures/common/environments.py`, en esta lista, en `.env.example` y con su carpeta.
- Los nombres de carpetas y ficheros van en inglés.
- La terminología sale de `glossary.md`, en la raíz de este repo. Para la etiqueta exacta de un botón o campo, manda el `.po` del repo de código correspondiente.

## Estructura

```text
.claude/skills/   skills de este repo; para crear o mejorar una, usa /create-skills
glossary.md       términos pt/en y conceptos para redactar los materiales
captures/         guiones de captura con Playwright
  common/         claves y aplicaciones (environments.py), acceso (access.py) y capturas (shots.py)
  scripts/        un guion por how-to
  record.py       graba un flujo con playwright codegen, con la sesión ya iniciada
  check_access.py comprueba el acceso a cada aplicación de staging
pt-mz/            proyecto Jupyter Book de Mozambique
en-sz/            proyecto Jupyter Book de Eswatini
landing/          portada de la web, con enlaces a los dos proyectos
.github/workflows/ publicación en GitHub Pages al subir a main
```

Dentro de cada proyecto de idioma-país:

- `how-to/`: una tarea concreta por página, agrupadas por área.
- `explanation/`: el porqué de un funcionamiento.
- `reference/`: descripción exacta de la aplicación, para consultar: campos de fichas y formularios, estados y ciclos de vida, catálogos (valores de los desplegables), roles y permisos, avisos y correos que recibe cada usuario final, mensajes de la aplicación y glosario para usuarios finales.
- `guides/`: guías finales que componen how-to y explicaciones con `{include}`.
- `images/`: capturas generadas por los guiones.
