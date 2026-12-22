"""Capturas: dónde se guardan y cómo se tapan los datos reales."""

from playwright.sync_api import Page

from .access import REPO_ROOT
from .environments import APPS, check

MASK_COLOR = "#d5dae0"


class Shooter:
    """Guarda las capturas de una tarea en <idioma-país>/images/<área>/<tarea>-<nombre>.png.

    En cada captura aplica el estilo de captura de la aplicación (capture_css, que
    quita lo que no debe salir nunca) y tapa lo que la aplicación pide tapar siempre
    (always_mask), más lo que se le pase en mask. El estilo solo vale mientras se
    hace la captura: la página no cambia.
    """

    def __init__(self, locale: str, app: str, area: str, task: str) -> None:
        self.locale = check(locale, app)
        self.app = APPS[app]
        self.dir = REPO_ROOT / self.locale / "images" / area
        self.task = task
        self.dir.mkdir(parents=True, exist_ok=True)

    def __call__(self, page: Page, name: str, *, target=None, mask=()) -> None:
        path = self.dir / f"{self.task}-{name}.png"
        masks = [page.locator(s) for s in self.app.always_mask] + list(mask)
        (target or page).screenshot(
            path=path,
            mask=masks,
            mask_color=MASK_COLOR,
            style=self.app.capture_css or None,
            animations="disabled",
        )
        print(f"  {path.relative_to(REPO_ROOT)}")


def hide_text(page: Page, selector: str) -> None:
    """Oculta el texto de unas celdas dejando su forma, para tapar datos reales en listados.

    Es más limpio que la opción mask de Playwright cuando hay muchas celdas, porque
    mask tapa rectángulos que pueden salirse de la tabla.
    """
    page.add_style_tag(content=f"""
        {selector}, {selector.replace(",", " *,")} * {{
            color: transparent !important;
            text-shadow: none !important;
        }}
        {selector} {{ background: {MASK_COLOR} !important; }}
        {selector.replace(",", " img,")} img {{ visibility: hidden; }}
    """)
