# Materiales de ayuda de SIRH y de la Oficina Virtual

Este repositorio contiene los materiales de ayuda para usuarios de SIRH y de la Oficina Virtual (en portugués, Portal do Utente): how-to, páginas de explicación, referencia y guías finales. Se publican como web y PDF.

**Estado: en montaje.** Mientras se monta, las decisiones están en el plan de trabajo «Flujo de trabajo para los materiales de ayuda de SIRH». Si algo no está ni aquí ni en el plan, pregunta antes de decidir.

## Reglas que siempre se cumplen

- **Los repos de código son de solo lectura.** En los clones de `sirh` y `sirh-customer-portal` no hagas nunca commit ni push, no cambies de rama y no modifiques ningún fichero, aunque la persona usuaria tenga permisos de escritura. Si hace falta actualizar un clon, pídele que lo haga ella.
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

- `pt-mzq/`: materiales de Mozambique, en portugués (SIRH y Portal do Utente).
- `en-esw/`: materiales de Eswatini, en inglés (solo SIRH; Eswatini no tiene Portal todavía).
- Los nombres de carpetas y ficheros van en inglés.
- La terminología sale de `glossary.md`, en la raíz de este repo. Para la etiqueta exacta de un botón o campo, manda el `.po` del repo de código correspondiente.

## Estructura

```text
.claude/skills/   skills de este repo; para crear o mejorar una, usa /create-skills
glossary.md       términos pt/en y conceptos para redactar los materiales
captures/         guiones de captura con Playwright
  common/         funciones compartidas por los guiones
  config/         configuración por entorno (staging-arasul, staging-esw)
  scripts/        un guion por how-to
pt-mzq/           proyecto Jupyter Book de Mozambique
en-esw/           proyecto Jupyter Book de Eswatini
landing/          portada de la web, con enlaces a los dos proyectos
.github/workflows/ publicación en GitHub Pages al subir a main
```

Dentro de cada proyecto de país:

- `how-to/`: una tarea concreta por página, agrupadas por área.
- `explanation/`: el porqué de un funcionamiento.
- `reference/`: glosario y roles de usuario.
- `guides/`: guías finales que componen how-to y explicaciones con `{include}`.
- `images/`: capturas generadas por los guiones.
