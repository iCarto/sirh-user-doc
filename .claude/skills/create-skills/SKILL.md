---
name: create-skills
description: >-
  Guía para diseñar y redactar una skill de este repo: cuándo crear o
  actualizar, cómo estructurarla, cómo apuntar a las fuentes sin duplicar
  reglas, y checklist de calidad para que sea fácil de elegir y de seguir.
  Usar al crear o mejorar una skill en .claude/skills/.
---

# Skill: Cómo construir una skill

## Propósito

Definir una receta repetible para crear o mejorar skills en `.claude/skills/` que:

- Sean **fáciles de elegir** (el nombre y la descripción bastan para saber cuándo usarlas).
- Sean **accionables** (pasos y checklists, no texto genérico).
- No dupliquen ni contradigan las reglas de `AGENTS.md`.
- Sean fáciles de mantener (cambios pequeños, alcance claro, rutas correctas).

## Documentación del repositorio (leer según afecte)

- Reglas del repo, idiomas y estructura: `<AGENTS.md>`
- Decisiones del flujo de trabajo, mientras el repo está en montaje: el plan «Flujo de trabajo para los materiales de ayuda de SIRH» (enlazado desde `AGENTS.md`)
- Terminología pt/en: `<glossary.md>`

## Cuándo usar esta skill

- Vas a crear una skill nueva o quieres mejorar una existente.
- Detectas que una skill repite reglas que ya están en `AGENTS.md`.
- Quieres unificar el formato y el estilo de las skills del repo.

## Principio clave: frontera entre skills y reglas

- **`AGENTS.md` (reglas)**: lo que siempre se cumple en el repo: solo lectura en los repos de código, idiomas, datos sensibles, estructura. Es la fuente de verdad.
- **`.claude/skills/` (recetas)**: pasos, checklists, criterios de decisión y plantillas para hacer una tarea concreta sin reinventarla.

Regla práctica: si una sección dice **qué se cumple siempre en el repo**, va a `AGENTS.md`. Si dice **cómo hacer una tarea**, va a la skill.

## Pasos operativos

1. Elige el **nombre**.
   - En inglés y en kebab-case (palabras en minúscula separadas por guiones), por ejemplo `write-how-to`.
   - La skill vive en `.claude/skills/<nombre>/SKILL.md`, y el campo `name` coincide con el nombre de la carpeta. Así se lanza con `/<nombre>`.

2. Formula el **problema** en una frase.
   - «Redactar un how-to a partir de una página de `docs/users`.»
   - «Escribir o arreglar el guion de captura de un how-to.»

3. Decide el **tipo de skill** (uno solo):
   - **Receta**: pasos concretos para hacer una tarea (la más común).
   - **Checklist**: lista de verificación para revisar algo.
   - **Plantilla**: texto reutilizable (por ejemplo, la cabecera de un how-to), siempre con su contexto de uso.

4. Busca y enlaza la **fuente de verdad**.
   - Identifica 1–3 fuentes relevantes (`AGENTS.md`, una página de `docs/users` de un repo de código, el glosario) y enlázalas con formato `<ruta/relativa>`.
   - La skill no repite la fuente: **apunta** a ella y resume solo lo necesario para hacer la tarea.

5. Diseña la **estructura mínima** (ver plantilla abajo).
   - Mantén la skill corta; si crece, divídela en varias o pasa las reglas estables a `AGENTS.md`.

6. Añade **criterios de decisión** y **anti-patrones**.
   - Criterios: «si pasa X, haz Y».
   - Anti-patrones: síntoma y qué hacer para corregirlo.

7. Revisa la **coherencia y el mantenimiento**.
   - Comprueba que las rutas existen.
   - Evita contradicciones con `AGENTS.md`.
   - No prometas pasos que el repo todavía no permite (por ejemplo, una herramienta que aún no está instalada).

## Plantilla recomendada (estructura)

Incluye estas secciones, en este orden (puedes adaptar los nombres, pero no quites ninguna sin motivo):

- `## Propósito`
- `## Documentación del repositorio (leer según afecte)`
- `## Cuándo usar esta skill`
- `## Pasos operativos` (numerados)
- `## Casos particulares (pocos)` (si aplica)
- `## Anti-patrones`
- `## Checklist rápido`
- `## Plantilla textual` (opcional; solo si aporta)

## Guías de redacción

- Escribe en **imperativo** y con condiciones claras: «si…, entonces…».
- Una idea por punto; evita párrafos largos.
- Da nombres concretos de carpetas y ficheros.
- Si hay varias opciones, indica la decisión tomada y enlaza dónde está escrita.
- Escribe pensando en quien la lanza: una persona sin perfil de programadora.

## Checklist rápido (para aceptar una skill)

- [ ] El `name` es corto, en inglés, en kebab-case y coincide con el nombre de la carpeta.
- [ ] La `description` permite elegir la skill sin abrirla.
- [ ] La skill enlaza a sus fuentes de verdad con `<ruta/relativa>`.
- [ ] No repite reglas: lo estable vive en `AGENTS.md`; la skill es operativa.
- [ ] Incluye pasos accionables y al menos un criterio «si X → haz Y».
- [ ] Incluye anti-patrones con síntoma y corrección.
- [ ] No contradice `AGENTS.md`, en especial la regla de solo lectura en los repos de código.

## Anti-patrones (en skills)

- Skill que solo explica algo en general («qué es un how-to») sin pasos.
- Skill que copia un documento entero y acaba distinta del original.
- Skill que mezcla varios problemas («redactar + capturar + publicar») sin una frontera clara.
- Skill que pide confirmar cada detalle a la persona usuaria en lugar de seguir una receta.

## Plantilla textual

Plantilla base para crear nuevas skills: `<assets/skill-template.md>`.
