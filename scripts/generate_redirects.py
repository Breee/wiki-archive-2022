from html import escape
from pathlib import Path
import shutil

output = Path("public")
shutil.rmtree(output, ignore_errors=True)
pages = {"": "docs/", "docs": "docs/"}
for section, suffixes in {
    "wok": ("", "getting-started", "configuration", "vault"),
    "stack": ("", "setup", "services", "virtual-machines"),
    "ai": ("", "setup", "contexts", "observability"),
}.items():
    for suffix in suffixes:
        old = section + (f"/{suffix}" if suffix else "")
        new = f"docs/{old}/"
        pages[old] = new
        pages[f"docs/{old}"] = new

for old, new in pages.items():
    url = f"https://breee.github.io/wiki/{new}"
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={url}"><link rel="canonical" href="{url}"><meta name="robots" content="noindex"><title>Documentation moved</title></head>
<body><p>Documentation moved to <a href="{url}">{escape(url)}</a>.</p></body></html>
"""
    destination = output / old / "index.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(html)

(output / ".nojekyll").write_text("")
(output / "404.html").write_text((output / "index.html").read_text())
print(f"Generated {len(pages)} redirects")
