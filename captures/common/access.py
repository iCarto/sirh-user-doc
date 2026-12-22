"""Acceso a las aplicaciones de staging: lee el .env, inicia sesión y guarda la sesión.

La sesión se guarda en captures/.auth/<idioma-país>-<aplicación>.json, que no se
sube al repo. Así los guiones y las grabaciones con codegen empiezan ya dentro de
la aplicación, sin escribir la contraseña.
"""

import os
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import Browser, Page, expect

from .environments import APPS, App, check, env_prefix

REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = REPO_ROOT / ".env"
AUTH_DIR = REPO_ROOT / "captures" / ".auth"
VIEWPORT = {"width": 1280, "height": 800}
LOGIN_TIMEOUT = 20_000


@dataclass(frozen=True)
class Target:
    """Una aplicación en el staging de una clave de idioma y país."""

    locale: str
    app_key: str
    app: App
    url: str
    user: str
    password: str

    def url_for(self, path: str = "") -> str:
        """Dirección de una pantalla, p. ej. target.url_for("users/user/add/")."""
        return urljoin(self.url, path)

    @property
    def auth_file(self) -> Path:
        return AUTH_DIR / f"{self.locale}-{self.app_key}.json"


def read_env() -> dict[str, str]:
    """Variables del .env; las del entorno del sistema tienen prioridad."""
    values: dict[str, str] = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip("\"'")
    values.update(os.environ)
    return values


def missing_vars(locale: str, app: str, env: dict[str, str] | None = None) -> list[str]:
    env = read_env() if env is None else env
    prefix = env_prefix(locale, app)
    return [prefix + n for n in ("URL", "USER", "PASSWORD") if not env.get(prefix + n)]


def base_url(url: str, app: App) -> str:
    """Dirección de la pantalla principal, aunque en el .env se haya puesto la de entrada.

    Es fácil copiar del navegador la dirección de la pantalla de entrada
    (…/login, …/gestion/login/?next=/gestion/). Si se usara tal cual, los guiones
    volverían a esa pantalla al empezar, aunque la sesión ya estuviera iniciada.
    """
    url = urlsplit(url)._replace(query="", fragment="").geturl()
    url = url if url.endswith("/") else url + "/"
    login = app.login_path.strip("/") + "/"
    return url.removesuffix(login) if url.endswith("/" + login) else url


def target(locale: str, app: str) -> Target:
    """Datos de acceso a una aplicación. Para con un mensaje si falta algo en el .env."""
    locale = check(locale, app)
    env = read_env()
    missing = missing_vars(locale, app, env)
    if missing:
        raise SystemExit(
            f"Faltan valores en {ENV_FILE}: {', '.join(missing)}. "
            "Copia los que falten de .env.example y rellénalos."
        )
    prefix = env_prefix(locale, app)
    return Target(
        locale=locale,
        app_key=app,
        app=APPS[app],
        url=base_url(env[prefix + "URL"], APPS[app]),
        user=env[prefix + "USER"],
        password=env[prefix + "PASSWORD"],
    )


def login(browser: Browser, t: Target) -> Path:
    """Inicia sesión, guarda la sesión en t.auth_file y devuelve su ruta."""
    context = browser.new_context(viewport=VIEWPORT)
    page = context.new_page()
    page.goto(t.url_for(t.app.login_path))
    page.locator(t.app.user_field).fill(t.user)
    page.locator(t.app.password_field).fill(t.password)
    page.locator(t.app.submit).click()

    if t.app.login_kind == "django":
        # Si el inicio de sesión falla, Django vuelve a mostrar el formulario.
        expect(page.locator(t.app.password_field)).to_have_count(0, timeout=LOGIN_TIMEOUT)
    else:
        # Las aplicaciones salen de la pantalla de entrada al iniciar sesión.
        login_url = re.compile(re.escape(t.url_for(t.app.login_path)) + r"/?([?#].*)?$")
        expect(page).not_to_have_url(login_url, timeout=LOGIN_TIMEOUT)
        page.wait_for_load_state("networkidle")

    t.auth_file.parent.mkdir(parents=True, exist_ok=True)
    context.storage_state(path=t.auth_file)
    context.close()
    return t.auth_file


def open_page(browser: Browser, t: Target) -> Page:
    """Inicia sesión y devuelve una página nueva ya dentro de la aplicación."""
    auth_file = login(browser, t)
    context = browser.new_context(storage_state=auth_file, viewport=VIEWPORT)
    return context.new_page()
