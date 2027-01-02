"""Adds the sealed packs to the library: python tools/sealed.py <listing>

sealed/<id>.oxide opens only in the game. sealed/<id>.json is its card: what the index says of it, without the file. sealed/<id>.webp, if there is one, is its cover.
"""
import hashlib, json, sys
from pathlib import Path

out, here = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "sealed"
index = json.loads((out / "index.json").read_text(encoding="utf-8"))
for card in sorted(here.glob("*.json")):
    pack, data = json.loads(card.read_text(encoding="utf-8")), card.with_suffix(".oxide").read_bytes()
    assert data.startswith(b"OXSEAL"), f"{card.stem}.oxide is not sealed"
    assert pack["id"] == card.stem and all(p["id"] != card.stem for p in index["packs"]), f"{card.stem}: wrong or taken id"
    sha = hashlib.sha256(data).hexdigest()
    file = f"{card.stem}-{sha[:12]}.oxide"
    (out / file).write_bytes(data)
    picture = card.with_suffix(".webp")
    if picture.exists():
        seen = picture.read_bytes()
        assert len(seen) <= 300_000, f"{picture.name} is heavier than 300 KB"
        pack["cover"] = f"{card.stem}-{hashlib.sha256(seen).hexdigest()[:12]}.webp"
        (out / pack["cover"]).write_bytes(seen)
    index["packs"].append({**pack, "file": file, "size": len(data), "sha256": sha})
index["packs"].sort(key=lambda p: p["id"])
(out / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
print("ok:", len(index["packs"]), "packs")
