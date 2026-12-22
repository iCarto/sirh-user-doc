"""Graba un flujo con playwright codegen, con la sesión ya iniciada.

Uso, desde la raíz del repo:

    uv run python captures/record.py <idioma-país> <aplicación> <tarea>
    uv run python captures/record.py pt-mz portal renew-licence

Claves de idioma y país y aplicaciones: captures/common/environments.py.

Abre un navegador dentro de la aplicación y una ventana con el código que se va
grabando. Al cerrar el navegador, la grabación queda en
captures/recordings/<tarea>.py, que no se sube al repo (contiene la dirección
de staging y los datos que se hayan escrito).
"""

import subprocess
import sys

from common.access import REPO_ROOT, VIEWPORT, login, target
from common.environments import APPS, LOCALES
from playwright.sync_api import sync_playwright

RECORDINGS_DIR = REPO_ROOT / "captures" / "recordings"
USAGE = (
    "Uso: uv run python captures/record.py <idioma-país> <aplicación> <tarea>\n"
    f"  <idioma-país>: {', '.join(LOCALES)}\n"
    f"  <aplicación>: {', '.join(APPS)}"
)


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit(USAGE)
    locale, app, task = sys.argv[1], sys.argv[2], sys.argv[3].removesuffix(".py")

    t = target(locale, app)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        auth_file = login(browser, t)
        browser.close()
    print(f"Sesión iniciada en {t.app.title} ({t.locale}).")

    RECORDINGS_DIR.mkdir(parents=True, exist_ok=True)
    output = RECORDINGS_DIR / f"{task}.py"
    print(f"Grabando en {output.relative_to(REPO_ROOT)}. Cierra el navegador para terminar.")
    subprocess.run(
        [
            sys.executable, "-m", "playwright", "codegen",
            "--target", "python",
            "--load-storage", str(auth_file),
            "--viewport-size", f"{VIEWPORT['width']},{VIEWPORT['height']}",
            "--output", str(output),
            t.url,
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
