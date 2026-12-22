# sirh-user-doc

Materiales de ayuda para los usuarios finales de SIRH y de la Oficina Virtual (OV). Se publican en <https://icarto.github.io/sirh-user-doc/>.

Las reglas del repo están en [AGENTS.md](AGENTS.md). Este README explica cómo preparar tu equipo y cómo elaborar un material.

Los materiales se organizan por **clave de idioma y país**. Cada clave tiene su carpeta y su entorno de staging:

| Clave   | Materiales               | Aplicaciones                                                          |
| ------- | ------------------------ | --------------------------------------------------------------------- |
| `pt-mz` | Mozambique, en portugués | SIRH, Portal do Utente (Oficina Virtual) y sus dos paneles de gestión |
| `en-sz` | Eswatini, en inglés      | SIRH y su panel de gestión                                            |

En los comandos, cada aplicación tiene un nombre corto: `sirh`, `sirh-admin` (panel de gestión de SIRH), `portal` y `portal-admin` (panel de gestión del Portal).

## Preparar el equipo (una sola vez)

Necesitas:

- VSCode con la extensión Claude Code.
- Una cuenta de GitHub con acceso a los repos de iCarto.
- La dirección y las credenciales de staging de cada aplicación de la tabla anterior.

Escribe los comandos en la terminal de VSCode (**Terminal › New Terminal**). En Windows, esa terminal debe ser PowerShell: si el panel de la terminal muestra otra (cmd, bash), elige PowerShell en la flecha junto al `+`. Si un paso tiene dos comandos, usa el de tu sistema.

1. **Instala Git.**
   - Ubuntu: `sudo apt install git`
   - Windows: `winget install --id Git.Git -e`. Si pide permiso para hacer cambios en el equipo, acéptalo. Si `winget` no existe, descarga Git de <https://git-scm.com> e instálalo con las opciones por defecto.

   Cierra y vuelve a abrir VSCode. `git --version` muestra un número de versión. En Windows, Claude Code no funciona sin Git: instálalo antes de usar Claude Code.

2. **Identifícate en Git**, con el correo de tu cuenta de GitHub. En la terminal, escribe:

   ```text
   git config --global user.name "Nombre Apellido"
   git config --global user.email "tu-correo@ejemplo.com"
   ```

3. **Instala uv**, que instala Python, Jupyter Book y Playwright:
   - Ubuntu: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

   Cierra y vuelve a abrir VSCode. `uv --version` muestra un número de versión.

4. **Instala Typst 0.15.1**, que genera los PDF. Se guarda en la misma carpeta que uv.

   Ubuntu:

   ```text
   curl -fsSL https://github.com/typst/typst/releases/download/v0.15.1/typst-x86_64-unknown-linux-musl.tar.xz | tar -xJ --strip-components=1 -C ~/.local/bin typst-x86_64-unknown-linux-musl/typst
   ```

   Windows:

   ```text
   cd ~
   $ProgressPreference = 'SilentlyContinue'
   Invoke-WebRequest https://github.com/typst/typst/releases/download/v0.15.1/typst-x86_64-pc-windows-msvc.zip -OutFile typst.zip
   Expand-Archive typst.zip -DestinationPath typst-tmp
   Move-Item typst-tmp\typst-x86_64-pc-windows-msvc\typst.exe $HOME\.local\bin\
   Remove-Item -Recurse typst.zip, typst-tmp
   ```

   `typst --version` muestra `typst 0.15.1`. En Windows, si `Move-Item` da error o `typst` no se encuentra, uv no está en `$HOME\.local\bin`: repite el paso 3.

5. **Comprueba Node.js**, que usa Jupyter Book: `node --version`.
   - Si no lo encuentra, no hagas nada: Jupyter Book lo instala la primera vez que lo uses (paso 11).
   - Si muestra `v22` o más, ya está.
   - Si muestra un número menor (`v18`, `v20`), desinstálalo; si no, Jupyter Book falla. En Ubuntu: `sudo apt remove nodejs`. En Windows: **Configuración › Aplicaciones**; si no aparece ahí, pregunta a Claude Code cómo quitarlo. Después, cierra y vuelve a abrir VSCode.

6. **Clona los repos.** Crea una carpeta de trabajo (por ejemplo, `repos-sirh`), ábrela en VSCode (**File › Open Folder**) y, en la terminal:

   ```text
   git clone --branch development https://github.com/iCarto/sirh-user-doc.git
   git clone --branch development https://github.com/iCarto/sirh.git
   git clone --branch development https://github.com/iCarto/sirh-customer-portal.git
   ```

   Si Git pide entrar en GitHub, acepta la ventana que se abre (de VSCode, de Git o del navegador). Quedan tres carpetas. `sirh` y `sirh-customer-portal` son de solo lectura: no cambies nada en ellas.

7. **Abre `sirh-user-doc` en VSCode** (**File › Open Folder**). A partir de aquí, todos los comandos se escriben en la terminal de esta ventana, en la raíz del repo.

8. **Crea el fichero `CLAUDE.md`** en la raíz de `sirh-user-doc`, desde VSCode: en el explorador de la izquierda, pulsa el icono **New File** y escribe `CLAUDE.md`. No uses el Bloc de notas: lo guardaría como `CLAUDE.md.txt`. Dentro, escribe esta única línea:

   ```text
   @AGENTS.md
   ```

   Así Claude Code lee las reglas del repo. Este fichero no se sube al repo.

9. **Instala las dependencias:**

   ```text
   uv sync
   uv run playwright install chromium
   ```

   La primera tarda unos minutos y termina sin errores. La segunda descarga el navegador de Playwright.

10. **Rellena el `.env`**, que guarda las direcciones y las credenciales de staging. No se sube al repo.

    ```text
    cp .env.example .env
    ```

    Abre `.env` y rellena:
    - Un bloque por clave y aplicación, con su dirección, usuario y contraseña. Por ejemplo, `PT_MZ_PORTAL_URL`, `PT_MZ_PORTAL_USER` y `PT_MZ_PORTAL_PASSWORD`.
    - `SIRH_REPO_PATH`: la ruta completa de la carpeta `sirh`, por ejemplo `/home/tu-usuario/repos-sirh/sirh` o `C:\Users\tu-usuario\repos-sirh\sirh`.
    - `SIRH_PORTAL_REPO_PATH`: la ruta completa de la carpeta `sirh-customer-portal`.

11. **Comprueba que todo funciona.** Entra en la carpeta de Mozambique y genera la web y el PDF:

    ```text
    cd pt-mz
    uv run jupyter book build --html --pdf
    cd ..
    ```

    Si pregunta `Install Node.js in '...'? (y/N)`, escribe `y` y pulsa Intro. Ha ido bien si termina sin `💥` ni errores y hay algún PDF en `pt-mz/_build/exports/`.

    Después, comprueba el acceso a staging:

    ```text
    uv run python captures/check_access.py
    ```

    Muestra una línea por aplicación. Ha ido bien si salen `OK` las que has rellenado en el `.env`. Si alguna sale `ERROR`, la línea dice qué revisar.

    Por último, prueba la grabación:

    ```text
    uv run python captures/record.py pt-mz sirh prueba
    ```

    Ha ido bien si la terminal muestra `Sesión iniciada en SIRH (pt-mz).` y se abre un navegador dentro de SIRH. Cierra el navegador para terminar. Puedes borrar `captures/recordings/prueba.py`.

## Elaborar un material

Hay cuatro tipos de material. Cada uno tiene su carpeta y su skill:

| Tipo        | Carpeta                  | Qué es                                                                                    | Skill                                                                                                                          |
| ----------- | ------------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| How-to      | `<clave>/how-to/<área>/` | Una tarea concreta, con pasos y capturas.                                                 | [write-how-to](.claude/skills/write-how-to/SKILL.md), con capturas de [capture-script](.claude/skills/capture-script/SKILL.md) |
| Explicación | `<clave>/explanation/`   | El porqué de un funcionamiento, sin pasos.                                                | [write-explanation](.claude/skills/write-explanation/SKILL.md)                                                                 |
| Referencia  | `<clave>/reference/`     | Descripción exacta de la aplicación, para consultar (campos, estados, catálogos, roles…). | [write-reference](.claude/skills/write-reference/SKILL.md)                                                                     |
| Guía        | `<clave>/guides/`        | Reúne how-to y explicaciones para un perfil de usuario final. Es lo único que tiene PDF.  | [write-guide](.claude/skills/write-guide/SKILL.md)                                                                             |

`<área>` agrupa los how-to por tema (por ejemplo, `users` o `portal`); Claude propone cuál corresponde.

Una guía solo reúne páginas que ya existen: haz antes sus how-to y explicaciones.

Claude redacta con la skill del tipo; tú das permiso, revisas y publicas. Los pasos valen para todos los tipos, salvo el 3 (solo how-to) y el 6 (solo si el material está en una guía). Para **actualizar** un material, sigue los mismos pasos con su nombre; en un how-to, repite el paso 3 solo si cambió la pantalla.

1. **Actualiza los repos.** En la raíz de `sirh-user-doc`:

   ```text
   git switch development
   git pull
   git -C RUTA_DE_SIRH pull
   git -C RUTA_DEL_PORTAL pull
   ```

   Cambia `RUTA_DE_SIRH` y `RUTA_DEL_PORTAL` por las rutas de `SIRH_REPO_PATH` y `SIRH_PORTAL_REPO_PATH` de tu `.env`. Si alguna lleva espacios, ponla entre comillas.

2. **Decide qué material quieres**: de qué tipo, sobre qué y para qué clave. Cada página trata un solo tema. Cada material tiene un nombre corto en inglés que identifica todos sus ficheros; si no lo tienes claro, pídeselo a Claude. Por ejemplo:

   | Tipo        | Qué quieres                                                                    | Nombre corto       |
   | ----------- | ------------------------------------------------------------------------------ | ------------------ |
   | How-to      | Cómo renueva un utente su licencia desde el Portal, para pt-mz                 | `renew-permit`     |
   | Explicación | Por qué un utilizador de una DGB solo ve las explorações de su DGB, para pt-mz | `dgb-visibility`   |
   | Referencia  | Los estados de un processo, para pt-mz                                         | `procedure-states` |
   | Guía        | La guía de los utilizadores de una DGB, para pt-mz                             | `dgb-user`         |

   El how-to necesita el nombre ya en el paso 3. En los demás tipos puedes ir directo al paso 4 y describir lo que quieres con tus palabras; Claude pone el nombre.

3. **Solo para un how-to: graba el flujo y saca las capturas.**
   1. Graba la tarea en staging con el comando que te da Claude. Tiene la forma `record.py <clave> <aplicación> <tarea>`; en el ejemplo:

      ```text
      uv run python captures/record.py pt-mz portal renew-permit
      ```

      Reproduce la tarea en el navegador que se abre y ciérralo al terminar. La grabación queda en `captures/recordings/`.

   2. Pide a Claude las capturas: `/capture-script renew-permit`. Claude escribe el guion, te pide permiso antes de lanzarlo contra staging y revisa las capturas.

4. **Pide a Claude el texto** con la skill del tipo, seguida del nombre corto o de lo que quieres. Claude parte de la documentación de los repos de código (`docs/users`, `docs/scope`) y del glosario, te pregunta lo que falte y solo busca en el código si se lo autorizas. Al terminar, añade la página al menú de la web.
   - **How-to:** `/write-how-to renew-permit`. Claude redacta los pasos a partir de las capturas del paso 3.
   - **Explicación:** `/write-explanation dgb-visibility`. Claude redacta el porqué y enlaza los how-to relacionados.
   - **Referencia:** `/write-reference procedure-states`. Claude escribe la tabla o la lista que corresponde al tipo de dato, con las etiquetas exactas de la pantalla.
   - **Guía:** `/write-guide dgb-user`. Claude te pregunta qué tareas hace ese perfil y en qué orden, y reúne sus how-to y explicaciones. No los copia, los incluye: si después cambia un how-to, la guía cambia sola. Si falta alguna página, te lo dice para hacerla antes.

5. **Revisa la web** en tu equipo, desde la carpeta de la clave (en el ejemplo, `pt-mz`):

   ```text
   cd pt-mz
   uv run jupyter book start
   ```

   Abre la dirección que muestra la terminal (normalmente <http://localhost:3000>). Los cambios en los ficheros se ven al recargar. Si algo no está bien, díselo a Claude en la conversación y recarga para ver el cambio. Para parar la web, pulsa `Ctrl+C` en la terminal.

6. **Solo si el material está en una guía: genera el PDF.** Para antes la web del paso 5 con `Ctrl+C` (o abre otra terminal en la misma carpeta) y ejecuta:

   ```text
   uv run jupyter book build --pdf
   ```

   Los PDF quedan en `_build/exports/`, dentro de esa carpeta. Solo las guías tienen PDF propio; los how-to, explicaciones y referencias salen en el PDF de las guías que los incluyen. Revisa el de la guía afectada: los pasos numerados no deben volver a empezar en 1 y las tablas no deben salirse de la página.

7. **Guarda los cambios en `development`.** Pide a Claude: «Haz commit de los cambios y súbelos a development». El mensaje del commit va en inglés; Claude lo escribe.

8. **Publica** cuando estés conforme. Vuelve a la raíz de `sirh-user-doc` (desde la carpeta de la clave, `cd ..`) y ejecuta:

   ```text
   git switch main
   git pull
   git merge development
   git push
   git switch development
   ```

   Al subir a `main`, GitHub publica la web. Ha ido bien si, en la pestaña **Actions** del repo en GitHub, «Publish website» sale en verde; la web se actualiza en unos minutos.

## Si algo falla

- **`VIRTUAL_ENV=... does not match the project environment`**: es un aviso, no un error. Ignóralo.
- **`Required: >= 22.0.0`** al usar Jupyter Book: tienes un Node.js antiguo. Mira el paso 5 de la preparación.
- **`Faltan valores en ...\.env`**: falta un dato en el `.env` (paso 10). El mensaje dice qué variables.
- **`check_access.py` da `ERROR`** en una aplicación que antes funcionaba: puede haber caducado la contraseña de staging. Pide la nueva y cámbiala en el `.env`.
- **`Clave de idioma y país desconocida`** o **`no tiene la aplicación`**: revisa el comando; el mensaje dice qué valores valen.
- **El navegador de `record.py` no se abre en Ubuntu** y la terminal habla de dependencias que faltan: `uv run playwright install --with-deps chromium` (pide tu contraseña).
- **Cualquier otro error**: copia el mensaje en Claude Code y pregúntale.
