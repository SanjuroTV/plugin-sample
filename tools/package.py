"""Make the release's file, dist/sample-<version>.zip: the `sanjuro_sample` package, as Sanjuro will install it.
With a tag (`python3 tools/package.py v1.0.0`), it first checks that the tag is `v` and the plugin's version.

Only Python's standard library. Run it from the repository's root.
"""

import ast
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "sanjuro_sample"
NAME = "sample"


def version():
    """VERSION in the package, read without importing it (it needs Sanjuro)."""
    for node in ast.parse((PACKAGE / "__init__.py").read_text()).body:
        if isinstance(node, ast.Assign) and [getattr(t, "id", None) for t in node.targets] == ["VERSION"]:
            return ast.literal_eval(node.value)
    raise SystemExit("sanjuro_sample/__init__.py has no VERSION")


def files():
    """What goes in: the package's code, migrations and templates, nothing made by running it."""
    for path in sorted(PACKAGE.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix in {".py", ".html", ".js"}:
            yield path


def main(arguments):
    found = version()
    if arguments and arguments[0] != f"v{found}":
        raise SystemExit(f"The tag is {arguments[0]}, but the plugin's version is {found}: tag v{found}.")
    out = ROOT / "dist" / f"{NAME}-{found}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files():
            archive.write(path, path.relative_to(ROOT).as_posix())
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
