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


def row(pack, w, lang, root):
    """A card, with one of the printed pictures: always the same for the same pack."""
    by = escape(w["by"].format(author=pack["author"]))
    land = ("pines", "meadow", "ash")[sum(pack["id"].encode()) % 3]
    pictures = "".join(f'<img src="{root}files/place/{n}.webp" width="800" height="450" alt="" loading="lazy">' for n in (land, land + "-gold"))
    file = f'<a href="{root}listing/{escape(pack["file"])}" download>{w["file"].format(size=size(pack["size"]))}</a>'
    return f'<li><span class="print">{pictures}</span><div><h2>{said(pack["name"], lang)}</h2><p>{said(pack["description"], lang)}</p><p class="long">{by}, {escape(pack["license"])}</p>{file}</div></li>'


# The picture of the menu of the game, from the back to the front.
ORDER = "corner shadow-knight shadow-witch shadow-archer shadow-giant shadow-goblin pool ground chairs big master woman table boy man books-left books-right".split()


def piece(name, at, root):
    """One of them, in parts of the 1672 x 941 of the whole."""
    x, y, w, h, px, py = at
    style = f"left:{x / 16.72:.3f}%;top:{y / 9.41:.3f}%;width:{w / 16.72:.3f}%;height:{h / 9.41:.3f}%;transform-origin:{(px - x) / w:.2%} {(py - y) / h:.2%}"
    return f'<img class="piece" data-piece="{name}" src="{root}files/menu/{name}.webp" alt="" style="{style}">'


def main(out, release):
    packs = json.loads((out / "listing/index.json").read_text(encoding="utf-8"))["packs"]
    new = released(release.read_text(encoding="utf-8"))
    if new:
        (out / "version.json").write_text(json.dumps(new), encoding="utf-8")
    shutil.copytree(HERE / "files", out / "files", dirs_exist_ok=True)
    pieces, cast = json.loads(read("pieces.json")), json.loads(read("cast.json"))
    folder = {"en": "", "it": "it/"}
    for lang, w in json.loads(read("words.json")).items():
        other = "it" if lang == "en" else "en"
        for kind, under in [("home", ""), ("listing", "listing/")]:
            path = folder[lang] + under
            root = "../" * path.count("/") or "./"
            v = {**w, "lang": lang, "kind": kind, "site": SITE, "path": path, "path_en": under, "path_it": "it/" + under, "root": root, "home": folder[lang], "listing": folder[lang] + "listing/", "other": folder[other] + under, "other_lang": other}
            if kind == "listing":
                v |= {"title": w["packs_page_title"], "description": w["packs_description"]}
            v["packs"] = "\n".join(row(p, w, lang, root) for p in packs) or f'<li><div><p>{w["packs_none"]}</p></div></li>'
            v["more_packs"] = w["more_packs"].format(listing="listing/")
            v["needs"] = "\n".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in w["needs"])
            v["pieces"] = "\n".join(piece(n, pieces[n], root) for n in ORDER) + f'\n<div class="sheet-left" data-slides></div><img class="panel" data-slides src="{root}files/menu/panel.webp" alt="">'
            v["figures"] = "".join(f'<div class="figure{" on" * (i == 0)}" data-id="{c["id"]}"><img class="shadow" src="{root}files/cast/{c["id"]}-shadow.webp" width="{c["w"]}" height="{c["h"]}" alt="" loading="lazy"><img src="{root}files/cast/{c["id"]}.webp" width="{c["w"]}" height="{c["h"]}" alt="" loading="lazy"></div>' for i, c in enumerate(cast))
            v["names"] = "\n".join(f'<button type="button"{" class=on" * (i == 0)} data-id="{c["id"]}">{c["name"][lang]}</button>' for i, c in enumerate(cast))
            v["abouts"] = "\n".join(f'<p data-id="{c["id"]}">{c["text"][lang]}</p>' for c in cast)
            v["setup"], v["sum"], v["get_small"] = "https://github.com/thadoom/oxide20/releases", "", w["soon"]
            if new:
                v["get_small"] = w["get_small"].format(version=new["version"], mb=-(-new["size"] // (1 << 20)))
                v["setup"] = f'https://github.com/thadoom/oxide20/releases/download/v{new["version"]}/{SETUP}'
                v["sum"] = f'<p class="sum">{w["sum"]} <code>{new["sha256"]}</code></p>'
            v["main"] = Template(read(kind + ".html")).substitute(v)
            to = out / path / "index.html"
            to.parent.mkdir(parents=True, exist_ok=True)
            to.write_text(Template(read("page.html")).substitute(v), encoding="utf-8", newline="\n")
    print("ok:", new or "no release yet", f"{len(packs)} packs")


if __name__ == "__main__":
    evil = {"name": "<b>", "description": {"it": '"><script>'}, "author": "<i>", "license": "<", "id": "x", "file": "a.oxide", "size": 1}
    assert not re.search(r"<b>|<script|<i>", row(evil, {"by": "{author}", "file": "{size}"}, "en", ""))
    main(Path(sys.argv[1]), Path(sys.argv[2]))
