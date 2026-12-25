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


def main(out, release):
    packs = json.loads((out / "listing/index.json").read_text(encoding="utf-8"))["packs"]
    new = released(release.read_text(encoding="utf-8"))
    if new:
        (out / "version.json").write_text(json.dumps(new), encoding="utf-8")
    shutil.copytree(HERE / "files", out / "files", dirs_exist_ok=True)
    cast = json.loads(read("cast.json"))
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
            v["heroes"] = "\n".join(f'<article data-id="{c["id"]}"{" class=on" * (i == 0)}><div class="figure"><img class="shadow" src="{root}files/cast/{c["id"]}-shadow.webp" width="{c["w"]}" height="{c["h"]}" alt="" loading="lazy"><img src="{root}files/cast/{c["id"]}.webp" width="{c["w"]}" height="{c["h"]}" alt="" loading="lazy"></div><div class="said"><h3>{c["name"][lang]}</h3><p>{c["text"][lang]}</p></div></article>' for i, c in enumerate(cast))
            v["names"] = "\n".join(f'<button type="button" data-id="{c["id"]}" aria-pressed="{str(i == 0).lower()}"><img src="{root}files/cast/{c["id"]}.webp" width="{c["w"]}" height="{c["h"]}" alt="" loading="lazy"><span>{c["name"][lang]}</span></button>' for i, c in enumerate(cast))
            v["shots"] = "\n".join(f'<figure class="shot" data-id="{n}"><div class="in"><img src="{root}files/film/{n}.webp" srcset="{root}files/film/{n}-800.webp 800w, {root}files/film/{n}.webp 1600w" sizes="100vw" width="1600" height="900" alt="" loading="lazy"><video src="{root}files/film/{n}.mp4" muted playsinline preload="none" aria-hidden="true"></video></div><figcaption><h3>{name}</h3><p>{text}</p></figcaption></figure>' for n, name, text in w["shots"])
            v["pips"] = '<li><svg viewBox="0 0 100 112"><path d="M50 2 97 29v54L50 110 3 83V29z"/></svg></li>' * len(w["shots"])
            v["stories"] = "\n".join(f'<article><img src="{root}files/story/{n}.webp" srcset="{root}files/story/{n}-800.webp 800w, {root}files/story/{n}.webp 1200w" sizes="(max-aspect-ratio: 6/5) 100vw, {60 if i == 0 else 45}vw" width="1200" height="800" alt="{alt}" loading="lazy"><div><h3>{name}</h3><p>{text}</p><p class="long">{long}</p></div></article>' for i, (n, name, text, long, alt) in enumerate(w["stories"]))
            v["phone_pictures"] = "".join(f'<img{" class=on" * (i == 0)} src="{root}files/phone/{lang}-{i}.webp" width="780" height="1688" alt="{alt}" loading="lazy">' for i, (_, alt) in enumerate(w["phone_tabs"]))
            v["phone_buttons"] = "".join(f'<button type="button" aria-pressed="{str(i == 0).lower()}">{name}</button>' for i, (name, _) in enumerate(w["phone_tabs"]))
            v["reasons"] = "\n".join(f"<div><dt>{name}</dt><dd>{text}</dd></div>" for name, text in w["reasons"])
            v["about"] = json.dumps({"@context": "https://schema.org", "@type": "VideoGame", "name": "Oxide20", "description": w["description"], "url": SITE + path, "image": SITE + "files/share-heroine.jpg", "gamePlatform": "PC", "operatingSystem": "Windows 10, Windows 11", "genre": "Role-playing game", "inLanguage": ["en", "it"], "author": {"@type": "Person", "name": "thaDoom", "url": "https://github.com/thadoom"}, "trailer": {"@type": "VideoObject", "name": w["trailer_label"], "description": w["description"], "thumbnailUrl": SITE + "files/film/trailer.webp", "contentUrl": f"{SITE}files/film/trailer-{lang}.mp4", "uploadDate": "2026-12-24", "duration": "PT59S"}}, ensure_ascii=False)
            v["setup"], v["sum"], v["get"], v["get_small"] = "https://github.com/thadoom/oxide20/releases", "", w["get_none"], ""
            # Only the first version is this far behind the page.
            v["try_note"] = w["try_note"] if new and new["version"].startswith("0.1.") else ""
            if new:
                v["get"] = w["get"].format(version=new["version"])
                v["get_small"] = w["get_small"].format(mb=-(-new["size"] // (1 << 20)))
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
