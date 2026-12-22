"""Capturas del how-to «Criar um utilizador de uma DGB» (panel de gestión de SIRH).

Claves con datos de ejemplo comprobados: las de EXAMPLES (pt-mz).
Entorno: el staging de la clave elegida (pt-mz: ARA-Sul). Dirección y credenciales
en el .env (<CLAVE>_SIRH_ADMIN_*).
Fuente: docs/users/usuarios-y-roles.md del repo sirh.

Crea en staging el usuario de ejemplo de la clave, hace las capturas y lo borra
al terminar. Si el usuario ya existe (por ejemplo, de una ejecución que falló),
lo borra antes de empezar.

Uso, desde la raíz del repo:

    uv run python captures/scripts/create-dgb-user.py pt-mz            # sin ver el navegador
    uv run python captures/scripts/create-dgb-user.py pt-mz --headed   # viendo el navegador
"""

import re
import secrets
import sys
from pathlib import Path

from playwright.sync_api import Page, expect, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.access import Target, open_page, target  # noqa: E402
from common.shots import Shooter, hide_text  # noqa: E402

APP = "sirh-admin"
AREA = "users"
TASK = "create-dgb-user"
GROUP = "decentralized_unit"

# Datos de ejemplo de cada clave cuya pantalla ya se ha comprobado en su staging.
# La unidad descentralizada se elige por el final de su nombre en el desplegable,
# no por su número interno, que cambia al recargar staging.
EXAMPLES = {
    "pt-mz": {"username": "exemplo_dgb", "unit": "DGBI", "password_prefix": "Exemplo-"},
}


def delete_example_user(page: Page, t: Target, username: str) -> None:
    """Borra el usuario de ejemplo si existe."""
    page.goto(t.url_for(f"users/user/?q={username}"))
    link = page.locator("#result_list tbody th a", has_text=username)
    exact = [a for a in link.all() if a.inner_text().strip() == username]
    if not exact:
        return
    exact[0].click()
    page.goto(page.url.split("change/")[0] + "delete/")
    page.locator("form input[type=submit]").click()
    expect(page.locator(".messagelist .success")).to_be_visible()
    print(f"Usuario de ejemplo {username} borrado.")


def capture(page: Page, t: Target, shot: Shooter, example: dict) -> None:
    password = example["password_prefix"] + secrets.token_urlsafe(9)

    # 1. Lista de usuarios, con el botón para añadir. Se tapan los datos de los usuarios reales.
    page.goto(t.url_for("users/user/"))
    hide_text(page, "#result_list tbody th, #result_list tbody td")
    shot(page, "01-user-list")

    # 2. Formulario de alta relleno.
    page.locator(".object-tools a.addlink").click()
    page.locator("#id_username").fill(example["username"])
    page.locator("#id_password1").fill(password)
    page.locator("#id_password2").fill(password)
    location = page.locator("#id_hydrological_location")
    dgb_label = location.locator("option").filter(has_text=f"> {example['unit']}").first.inner_text()
    location.select_option(label=dgb_label)
    shot(page, "02-add-form")
    page.locator("input[name=_save]").click()

    # 3. Ficha del usuario nuevo: grupo de la DGB en «Permissões».
    expect(page).to_have_url(re.compile(r"/users/user/\d+/change/"))
    page.locator("#id_groups_from").select_option(label=GROUP)
    page.locator("#id_groups_add").click()
    expect(page.locator("#id_groups_to option", has_text=GROUP)).to_have_count(1)
    groups = page.locator(".form-row.field-groups")
    groups.scroll_into_view_if_needed()
    shot(page, "03-groups", target=groups)
    page.locator("input[name=_save]").click()
    expect(page.locator(".messagelist .success")).to_be_visible()


def parse_args() -> tuple[str, bool]:
    args = [a for a in sys.argv[1:] if a != "--headed"]
    if len(args) != 1:
        raise SystemExit(f"Uso: create-dgb-user.py <{'|'.join(EXAMPLES)}> [--headed]")
    if args[0] not in EXAMPLES:
        raise SystemExit(
            f"{args[0]} aún no tiene datos de ejemplo en EXAMPLES. "
            "Comprueba su pantalla en staging y añádelos."
        )
    return args[0], "--headed" in sys.argv


def main() -> None:
    locale, headed = parse_args()
    example = EXAMPLES[locale]
    t = target(locale, APP)
    shot = Shooter(locale, APP, AREA, TASK)
    username = example["username"]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not headed)
        page = open_page(browser, t)
        try:
            delete_example_user(page, t, username)
            print("Capturas:")
            capture(page, t, shot, example)
        finally:
            delete_example_user(page, t, username)
            browser.close()


if __name__ == "__main__":
    main()
