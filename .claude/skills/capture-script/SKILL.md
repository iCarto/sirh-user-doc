---
name: capture-script
description: >-
  Convierte una grabación de playwright codegen en el guion de captura de un
  how-to, de cualquier aplicación (SIRH, Portal y sus paneles de gestión) y
  cualquier idioma-país (pt-mz, en-sz), lo lanza contra staging y revisa las
  capturas. Usar también para arreglar o relanzar un guion que ya existe.
---

# Skill: Guion de captura

## Propósito

Obtener las capturas de un how-to con un guion reproducible: crea sus propios datos de ejemplo, tapa los datos reales y deja staging como estaba.

## Documentación del repositorio (leer según afecte)

- Reglas del repo, sobre todo «Sin datos sensibles» y «Leer código, solo con permiso»: `<AGENTS.md>`
- Claves de idioma y país, aplicaciones y qué se tapa siempre en cada una: `<captures/common/environments.py>`
- Inicio de sesión y direcciones: `<captures/common/access.py>` (`target()`, `open_page()`, `url_for()`)
- Capturas y tapado: `<captures/common/shots.py>` (`Shooter`, `hide_text()`)
- Modelo **de forma** (estructura, datos de ejemplo, tapado, limpieza), no de contenido: `<captures/scripts/create-dgb-user.py>`
- Qué hace la pantalla y con qué reglas: `docs/users` o `docs/scope` del repo de código de la aplicación (rutas en `.env`: `SIRH_REPO_PATH`, `SIRH_PORTAL_REPO_PATH`).

## Cuándo usar esta skill

- Hay una grabación nueva en `captures/recordings/<tarea>.py`.
- Un guion de `captures/scripts/` falla o sus capturas ya no coinciden con la pantalla.
- Hay que relanzar un guion porque la interfaz ha cambiado.

## Pasos operativos

1. **Fija la clave de idioma y país, la aplicación y la tarea.**
   - Clave: `pt-mz` o `en-sz` (las de `environments.py`). Aplicación: `sirh`, `sirh-admin`, `portal` o `portal-admin`.
   - Tarea: en inglés y en kebab-case, con un verbo y su objeto (`renew-licence`, `filter-water-users`).
   - Si no hay grabación, da a la persona usuaria el comando y espera a que termine:
     `uv run python captures/record.py <idioma-país> <aplicación> <tarea>`
2. **Lee la grabación** para saber el orden de los pasos y las pantallas. No copies al guion la dirección de staging ni nada de lo escrito en ella (contraseñas, nombres).
   - Si se corta antes de terminar la tarea, completa los pasos con `docs/users` o `docs/scope`, preguntando a la persona usuaria o inspeccionando la pantalla en staging sin cambiar nada.
3. **Escribe `captures/scripts/<tarea>.py`** con la estructura del modelo:
   - Docstring: el how-to, la clave y la aplicación, la fuente y el uso.
   - La clave de idioma y país se recibe siempre como argumento (`<tarea>.py pt-mz`), aunque de momento solo haya un país.
   - Constantes `APP`, `AREA`, `TASK` y un diccionario `EXAMPLES` con los datos de ejemplo de cada clave. Solo entran las claves cuya pantalla ya se ha comprobado en su staging; con otra clave, el guion se para y lo dice.
   - En `main()`: `shot = Shooter(locale, APP, AREA, TASK)`; entra con `open_page(browser, target(locale, APP))` y navega con `t.url_for("<ruta>")`, directamente a cada pantalla.
   - Localiza elementos por `id`, `name` o atributos estables; en los paneles de gestión, los de Django (`#id_username`, `input[name=_save]`). Elige opciones de un desplegable por su texto, nunca por su número interno.
   - Datos de ejemplo con un prefijo reconocible en el idioma del material (`exemplo_` en `pt-mz`, `example_` en `en-sz`). Bórralos al empezar si ya existen y otra vez al terminar, dentro de un `finally`.
   - Contraseñas de ejemplo generadas en el guion, nunca fijas.
4. **Tapa los datos reales** en cada captura:
   - Lo que la aplicación tapa siempre ya lo hace `Shooter` (`always_mask` en `environments.py`).
   - Lo que se quita siempre, también: en SIRH, el hero de staging (fondo rojo y logo de la institución), con `capture_css`. No lo tapes ni lo recortes en el guion.
   - En SIRH y en los paneles de gestión: los datos de otras personas (nombres, NUIT, correos, teléfonos). En listados, `hide_text()` sobre las celdas; en zonas pequeñas, `mask=`.
   - En el Portal: solo el NUIT (tax number) de la cuenta, donde aparezca.
5. **Encuadra cada captura** en lo que el paso necesita. Si la pantalla tiene partes que no vienen al caso, captura solo el elemento (`target=`).
   - Se guardan en `<idioma-país>/images/<área>/<tarea>-NN-<qué-muestra>.png`.
6. **Pide permiso antes de lanzarlo**: el guion crea y borra datos en staging. Di qué datos y en qué aplicación.
7. **Lánzalo**: `uv run python captures/scripts/<tarea>.py <idioma-país>`. Si falla, corrige y relanza; el `finally` limpia los datos.
8. **Revisa cada captura abriéndola**: no se ve ningún dato real, el encuadre es el del paso y lo que el paso pide hacer se ve en la imagen. Si algo falla, ajusta el guion y relanza.

## Casos particulares

- **La tarea ya tiene guion y toca el otro idioma-país**: comprueba su pantalla en staging, añade sus datos a `EXAMPLES` y lanza el guion con la nueva clave. Si la pantalla difiere y el guion no se adapta con los datos de ejemplo, haz un guion por clave.
- **La tarea crea algo que no se puede borrar** desde la propia aplicación: no lo lances; explícalo a la persona usuaria y busca con ella otra forma (otra pantalla, datos que ya existan).
- **El inicio de sesión falla** con datos correctos: comprueba con `uv run python captures/check_access.py`. Si la pantalla de entrada ha cambiado, ajusta sus selectores en `environments.py`.
- **Una función de captura sirve para más de un guion**: muévela a `captures/common/shots.py`.

## Anti-patrones

- La dirección de staging o una contraseña aparecen en el guion → quítalas; salen del `.env`.
- `select_option("532")` → elige por texto (`select_option(label=...)`); los números cambian al recargar staging.
- Un rectángulo de `mask` tapa también filtros o botones → usa `hide_text()` sobre las celdas.
- Captura de una página larga entera para enseñar un campo → captura solo el elemento.
- El registro de ejemplo se queda en staging → el borrado va en `finally`.
- Copiar del modelo sus datos (usuario, DGB, grupo) → el modelo lo es por la forma; los datos salen de la tarea.

## Checklist rápido

- [ ] El guion no contiene la dirección de staging, contraseñas ni datos reales.
- [ ] Usa `target()`, `open_page()` y `Shooter` con la clave y la aplicación correctas.
- [ ] Crea sus datos de ejemplo y los borra al terminar, también si falla.
- [ ] Se ha lanzado con permiso de la persona usuaria y ha terminado sin errores.
- [ ] Cada captura se ha abierto y revisado: sin datos reales y con buen encuadre.
- [ ] Las capturas están en `<idioma-país>/images/<área>/` con el nombre de la tarea.
