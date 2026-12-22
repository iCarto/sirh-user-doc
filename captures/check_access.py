"""Comprueba que se puede entrar en cada aplicación de staging con los datos del .env.

Uso, desde la raíz del repo:

    uv run python captures/check_access.py

Solo inicia sesión; no cambia nada en staging.
"""

from common.access import login, missing_vars, read_env, target
from common.environments import APPS, LOCALES
from playwright.sync_api import Error, sync_playwright


def main() -> None:
    env = read_env()
    failures = 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for locale, info in LOCALES.items():
            for app in info.apps:
                label = f"{locale:6} {app:13} {APPS[app].title}"
                missing = missing_vars(locale, app, env)
                if len(missing) == 3:
                    print(f"--     {label}: sin configurar en el .env")
                    continue
                if missing:
                    failures += 1
                    print(f"ERROR  {label}: faltan {', '.join(missing)}")
                    continue
                try:
                    login(browser, target(locale, app))
                    print(f"OK     {label}")
                except AssertionError:
                    failures += 1
                    print(f"ERROR  {label}: no entra; revisa el usuario y la contraseña")
                except Error:
                    failures += 1
                    print(f"ERROR  {label}: no se abre la pantalla de entrada; revisa la dirección")
        browser.close()
    if failures:
        raise SystemExit(f"\n{failures} aplicación(es) con errores. Revisa sus datos en el .env.")


if __name__ == "__main__":
    main()
