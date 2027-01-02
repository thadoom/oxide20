"""Writes the stars in the index: python tools/votes.py <listing> <votes.jsonl>

Each line of the file is a comment of the votes issue: {"user": "ada", "body": "vote <pack> players|master <1-5>"}, oldest
first. Anybody can write there: a line that is not a vote counts for nothing, and of one person only the last one does.
"""
import json, re, sys
from pathlib import Path

VOTE = re.compile(r"vote ([a-z0-9-]{1,64}) (players|master) ([1-5])")


def count(lines):
    last = {}
    for line in lines:
        c = json.loads(line)
        m = VOTE.fullmatch((c["body"] or "").strip())
        if m:
            last[(c["user"], m[1], m[2])] = int(m[3])
    sums = {}
    for (_, pack, role), n in last.items():
        sums.setdefault((pack, role), []).append(n)
    return {k: [round(sum(v) / len(v), 2), len(v)] for k, v in sums.items()}


def main(out, votes):
    index = json.loads((out / "index.json").read_text(encoding="utf-8"))
    stars = count(x for x in votes.read_text(encoding="utf-8").splitlines() if x.strip())
    for p in index["packs"]:
        for role in ("players", "master"):
            p["stars_" + role] = stars.get((p["id"], role), [0, 0])
    (out / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print("ok:", sum(n for _, n in stars.values()), "votes")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
