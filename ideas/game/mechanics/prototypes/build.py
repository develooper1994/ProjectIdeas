"""Generate the dependency-free standalone HTML from the source files."""
from pathlib import Path
root = Path(__file__).resolve().parent
src = root / "src"
template = (src / "shell.html").read_text(encoding="utf-8")
out = template.replace("/* CORE */", (src / "engine.js").read_text(encoding="utf-8"))
out = out.replace("/* UI */", (src / "ui.js").read_text(encoding="utf-8"))
(root / "play.html").write_text(out, encoding="utf-8")
