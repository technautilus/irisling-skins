#!/usr/bin/env python3
"""Checks the skins of the library and writes the list that the app reads.

    library.py            checks every file in skins/
    library.py <folder>   and puts the skins with their list, library.json, there
"""
import hashlib, json, re, shutil, struct, sys, zlib
from pathlib import Path

SKINS = Path(__file__).resolve().parent.parent / "skins"
LICENCES = ("CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "MIT")
MOST = 2_000_000


class Wrong(Exception):
    pass


def value(data):
    """The texts of a value, and how many entries its lists have: {number: what}."""
    many, _ = struct.unpack_from("<HH", data, 0)
    at, made = 4, {}
    for _ in range(many):
        number, kind, n = struct.unpack_from("<HBB", data, at)
        at += 4
        if kind == 7:
            size, = struct.unpack_from("<I", data, at)
            made[number], size = data[at + 4:at + 4 + size].decode(), 4 + size
        elif kind == 8:
            break  # Nothing that is asked for here comes after a list.
        else:
            size = struct.calcsize("<%d%s" % (n, " BhHiIf"[kind]))
            made[number] = struct.unpack_from("<%d%s" % (n, " BhHiIf"[kind]), data, at)
        at += (size + 3) // 4 * 4
    return made


def entry(path):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.irisling", path.name) or path.is_symlink():
        raise Wrong("call it like my-skin.irisling: small letters, digits and single hyphens")
    skin = path.read_bytes()
    if len(skin) > MOST:
        raise Wrong(f"it is larger than {MOST} bytes")
    if skin[:4] != b"EYEP" or struct.unpack_from("<I", skin, 8)[0] != len(skin) or \
            struct.unpack_from("<I", skin, 12)[0] != zlib.crc32(skin[24:]):
        raise Wrong("it is no skin, or it is damaged")
    records, at = {}, 24
    for _ in range(struct.unpack_from("<I", skin, 20)[0]):
        kind, _, length = struct.unpack_from("<HHI", skin, at)
        records[kind] = skin[at + 8:at + 8 + length]
        at += 8 + (length + 3) // 4 * 4
    about, eyes = value(records.get(1, bytes(4))), value(records[2])[1][0]
    title, author, licence = (about.get(k, "").strip() for k in (1, 2, 3))
    if not title or not author:
        raise Wrong("it does not say its title and its author")
    if licence not in LICENCES:
        raise Wrong(f"its licence is {licence or 'missing'}; the library takes {', '.join(LICENCES)}")
    return {"file": f"skins/{path.name}", "sha256": hashlib.sha256(skin).hexdigest(), "title": title, "author": author,
            "licence": licence, "eyes": eyes}


def main(words):
    skins, faults, known = [], 0, {}
    for path in sorted(SKINS.iterdir()):
        try:
            one = entry(path)
            if one["sha256"] in known:
                raise Wrong(f"it is the same file as {known[one['sha256']]}")
            known[one["sha256"]] = path.name
            skins.append(one)
            print(f"{path.name}: {one['title']}, {one['eyes']} eyes, {one['licence']}, by {one['author']}")
        except (Wrong, struct.error, KeyError, IndexError, TypeError, UnicodeDecodeError) as fault:
            faults += 1
            print(f"{path.name}: {fault if isinstance(fault, Wrong) else 'it is not written as a skin should be'}")
    if faults:
        sys.exit(1)
    if words:
        to = Path(words[0])
        (to / "skins").mkdir(parents=True, exist_ok=True)
        for one in skins:
            shutil.copy(SKINS / Path(one["file"]).name, to / one["file"])
        skins.sort(key=lambda one: one["title"].casefold())
        (to / "library.json").write_text(json.dumps({"format": 1, "skins": skins}, indent=1, ensure_ascii=False) + "\n")


main(sys.argv[1:])
