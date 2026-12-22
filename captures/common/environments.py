"""Claves de idioma y país, y aplicaciones a las que se accede en cada staging.

Aquí no hay datos sensibles: las direcciones y las credenciales van en el .env,
con el prefijo de la clave y de la aplicación (p. ej. PT_MZ_PORTAL_URL).

Las claves son las de los catálogos de traducción de los repos de código
(pt-MZ.po, en-SZ.po), en minúsculas. Cada clave es además la carpeta de sus
materiales (pt-mz/, en-sz/).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class App:
    title: str
    # Forma de iniciar sesión: "django" (paneles de gestión) o "spa" (aplicaciones).
    login_kind: str
    # Pantalla de entrada, relativa a la dirección de la aplicación.
    login_path: str
    # Campos y botón del formulario de entrada.
    user_field: str
    password_field: str
    submit: str
    # Lo que se tapa en todas las capturas de la aplicación (p. ej. la cuenta con la que se entra).
    always_mask: tuple[str, ...] = ()
    # Estilo que se aplica solo mientras se hace cada captura, para quitar lo que no
    # debe salir nunca sin dejar hueco (p. ej. el hero rojo de staging).
    capture_css: str = ""


APPS: dict[str, App] = {
    "sirh": App(
        title="SIRH",
        login_kind="spa",
        login_path="login",
        # El campo se llama #username en pt-mz y #userName en en-sz.
        user_field="#username, #userName",
        password_field="#passwordInput",
        submit="button[type=submit]",
        # En staging, la cabecera lleva un hero rojo con el nombre de la aplicación y
        # el logo de la institución; no sale en los materiales. Se quita el hero y se
        # encogen a la altura del menú (64 px) los huecos que la página reserva para
        # la cabecera fija, que contaban con él. Las versiones nuevas los marcan con
        # data-layout; las anteriores (en-sz, a finales de 2026), con role.
        capture_css="""
            [data-layout="header-hero"], [role="hero"] { display: none !important; }
            [data-layout="drawer-header"], [role="drawer-header"] { min-height: 64px !important; }
        """,
    ),
    "sirh-admin": App(
        title="Panel de gestión de SIRH",
        login_kind="django",
        login_path="login/",
        user_field="#id_username",
        password_field="#id_password",
        submit="#login-form [type=submit]",
        always_mask=("#user-tools",),
    ),
    "portal": App(
        title="SIRH Customer Portal (Oficina Virtual)",
        login_kind="spa",
        login_path="login",
        user_field="#username",
        password_field="#passwordInput",
        submit="button[type=submit]",
    ),
    "portal-admin": App(
        title="Panel de gestión del SIRH Customer Portal",
        login_kind="django",
        login_path="login/",
        user_field="#id_username",
        password_field="#id_password",
        submit="#login-form [type=submit]",
        always_mask=("#user-tools",),
    ),
}


@dataclass(frozen=True)
class Locale:
    country: str
    language: str
    staging: str
    apps: tuple[str, ...]


LOCALES: dict[str, Locale] = {
    "pt-mz": Locale(
        country="Mozambique",
        language="portugués",
        staging="staging de ARA-Sul",
        apps=("sirh", "sirh-admin", "portal", "portal-admin"),
    ),
    "en-sz": Locale(
        country="Eswatini",
        language="inglés",
        staging="staging de Eswatini",
        apps=("sirh", "sirh-admin"),
    ),
}


def check(locale: str, app: str | None = None) -> str:
    """Devuelve la clave en minúsculas, o para con un mensaje que dice cuáles valen."""
    key = locale.lower()
    if key not in LOCALES:
        raise SystemExit(f"Clave de idioma y país desconocida: {locale}. Valen: {', '.join(LOCALES)}.")
    if app is not None and app not in LOCALES[key].apps:
        raise SystemExit(f"{key} no tiene la aplicación {app}. Tiene: {', '.join(LOCALES[key].apps)}.")
    return key


def env_prefix(locale: str, app: str) -> str:
    """Prefijo de las variables del .env: pt-mz + portal-admin -> PT_MZ_PORTAL_ADMIN_."""
    return f"{locale}_{app}_".upper().replace("-", "_")
