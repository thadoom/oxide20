"""Writes the site of the game: python tools/site.py <out> <release.json>

<out>/listing/ must already hold index.json and the packs. release.json is the answer of GitHub about the last release,
or an empty file when there is none. Packs are written by strangers: everything that comes from them is escaped.
"""
import json, re, shutil, sys
from html import escape
from pathlib import Path
from string import Template

SITE = "https://thadoom.github.io/oxide20/"
SETUP = "Oxide20-Setup.exe"
HERE = Path(__file__).resolve().parent.parent / "site"


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def released(answer):
    """What version.json says, or None."""
    if not answer.strip():
        return None
    r = json.loads(answer)
    version = r["tag_name"].removeprefix("v")
    setup = next(a for a in r["assets"] if a["name"] == SETUP)
    kind, sha = setup["digest"].split(":")
    assert re.fullmatch(r"\d+\.\d+\.\d+", version) and kind == "sha256" and re.fullmatch(r"[0-9a-f]{64}", sha), r["tag_name"]
    return {"version": version, "size": setup["size"], "sha256": sha}


def said(text, lang):
    """A text of a pack: one for all, or one for each language."""
    if isinstance(text, dict):
        text = text.get(lang) or text.get("en") or next(iter(text.values()), "")
    return escape(text)


def size(n):
    return f"{-(-n // 1024)} KB" if n < 1 << 20 else f"{n / (1 << 20):.1f} MB"


def row(pack, w, lang, folder):
    by = escape(w["by"].format(author=pack["author"]))
    file = f'<a href="{folder}{escape(pack["file"])}" download>{w["file"].format(size=size(pack["size"]))}</a>'
    return f'<li><div><h3>{said(pack["name"], lang)}</h3><p class="small">{by}, {escape(pack["license"])}</p></div><p>{said(pack["description"], lang)}</p><p class="side">{file}</p></li>'


def main(out, release):
    packs = json.loads((out / "listing/index.json").read_text(encoding="utf-8"))["packs"]
    new = released(release.read_text(encoding="utf-8"))
    if new:
        (out / "version.json").write_text(json.dumps(new), encoding="utf-8")
    shutil.copytree(HERE / "files", out / "files", dirs_exist_ok=True)
    folder = {"en": "", "it": "it/"}
    for lang, w in json.loads(read("words.json")).items():
        other = "it" if lang == "en" else "en"
        for kind, under in [("home", ""), ("listing", "listing/")]:
            path = folder[lang] + under
            root = "../" * path.count("/") or "./"
            v = {**w, "lang": lang, "kind": kind, "site": SITE, "path": path, "path_en": under, "path_it": "it/" + under, "root": root, "home": folder[lang], "listing": folder[lang] + "listing/", "other": folder[other] + under, "other_lang": other}
            if kind == "listing":
                v |= {"title": w["packs_page_title"], "description": w["packs_description"]}
            v["packs"] = "\n".join(row(p, w, lang, root + "listing/") for p in packs) or f'<li><p>{w["packs_none"]}</p></li>'
            v["more_packs"] = w["more_packs"].format(listing="listing/")
            v["needs"] = "\n".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in w["needs"])
            v["get"], v["sum"] = f'<p>{w["soon"]}</p>', ""
            if new:
                small = w["get_small"].format(version=new["version"], mb=-(-new["size"] // (1 << 20)))
                v["get"] = f'<a class="get" href="https://github.com/thadoom/oxide20/releases/download/v{new["version"]}/{SETUP}">{w["get"]}</a>\n<p class="small">{small} <a href="#{w["needs_id"]}">{w["needs_title"]}</a></p>'
                v["sum"] = f'<p class="small">{w["sum"]} <code>{new["sha256"]}</code></p>'
            v["main"] = Template(read(kind + ".html")).substitute(v)
            to = out / path / "index.html"
            to.parent.mkdir(parents=True, exist_ok=True)
            to.write_text(Template(read("page.html")).substitute(v), encoding="utf-8", newline="\n")
    print("ok:", new or "no release yet", f"{len(packs)} packs")


if __name__ == "__main__":
    evil = {"name": "<b>", "description": {"it": '"><script>'}, "author": "<i>", "license": "<", "file": "a.oxide", "size": 1}
    assert not re.search(r"<b>|<script|<i>", row(evil, {"by": "{author}", "file": "{size}"}, "en", ""))
    main(Path(sys.argv[1]), Path(sys.argv[2]))
