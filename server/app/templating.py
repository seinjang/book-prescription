from pathlib import Path

from fastapi.templating import Jinja2Templates

from .symptoms import GROUPS

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.globals["groups"] = GROUPS
