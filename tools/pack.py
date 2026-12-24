"""Offline consistency checks and client packaging, Python 3.11+."""
import argparse
import json
import re
import tomllib
import zipfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LANG = ROOT / "client/resourcepacks/WinterTown-ZH"
DATA = ROOT / "server/WinterTest/datapacks/wintertown"
SIDES = {"client", "server"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(file):
    try:
        return json.loads(file.read_text("utf-8"), object_pairs_hook=unique_object)
    except ValueError as exc:
        raise ValueError(f"{file}: {exc}") from exc


def validate_lock(lock):
    require(lock["dependencies"] == {"minecraft": "1.20.1", "forge": "47.4.32"},
            "Review the installer and client before changing the game or Forge version")
    mods = lock["mods"]
    require(mods, "Empty mod list")
    for field in ("path", "project", "slug"):
        require(len({m[field].casefold() for m in mods}) == len(mods), f"Duplicate {field}")
    by_side = {side: {m["project"] for m in mods if side in m["sides"]} for side in SIDES}
    for mod in mods:
        name = mod["path"]
        require(re.fullmatch(r"mods/[A-Za-z0-9_+.-]+\.jar", name), name)
        require(re.fullmatch(r"[A-Za-z0-9]+", mod["project"]) and
                re.fullmatch(r"[A-Za-z0-9]+", mod["versionID"]), name)
        expected = ("https://cdn.modrinth.com/data/" + mod["project"] +
                    "/versions/" + mod["versionID"] + "/" + name[5:])
        require(len(mod["downloads"]) == 1 and unquote(mod["downloads"][0]) == expected,
                f"Unexpected download: {name}")
        require(isinstance(mod["fileSize"], int) and mod["fileSize"] > 0, name)
        for algo, length in (("sha1", 40), ("sha512", 128)):
            digest = mod["hashes"][algo]
            require(len(digest) == length and re.fullmatch("[0-9a-f]+", digest), name)
        sides = set(mod["sides"])
        require(sides and sides <= SIDES, name)
        env = {s: "required" if s in sides else "unsupported" for s in SIDES}
        require(mod["env"] == env, f"Side mismatch: {name}")
        for side in sides:
            missing = set(mod["required"]) - by_side[side]
            require(not missing, f"{name} on {side} needs {missing}")
    return by_side


def validate_content():
    require(read_json(DATA / "pack.mcmeta")["pack"]["pack_format"] == 15, "Datapack format")
    require(read_json(LANG / "pack.mcmeta")["pack"]["pack_format"] == 15, "Resource format")
    for base in (DATA, LANG):
        for path in base.rglob("*"):
            require(not path.is_symlink(), f"Symlink: {path}")
            if path.suffix == ".json":
                read_json(path)
    config = ROOT / "server/config/readyplayerfun-common.toml"
    seconds = tomllib.loads(config.read_text("utf-8"))["Server"]["pauseWhileEmptySeconds"]
    require(type(seconds) is int and 1 <= seconds <= 360, "Invalid pause threshold")
    base = DATA / "data/wintertown/advancements"
    graph = {}
    for path in base.rglob("*.json"):
        node = "wintertown:" + path.relative_to(base).with_suffix("").as_posix()
        obj = read_json(path)
        require(obj["criteria"] and obj["display"]["title"], node)
        graph[node] = obj.get("parent")
    require("wintertown:home" in graph and graph["wintertown:home"] is None, "Missing root")
    for node in graph:
        seen = set()
        while node != "wintertown:home":
            require(node in graph and node not in seen, f"Missing parent or cycle: {node}")
            seen.add(node)
            node = graph[node]
    return len(graph)


def build(lock, version):
    fields = ("path", "hashes", "env", "downloads", "fileSize")
    files = [{key: m[key] for key in fields} for m in lock["mods"] if "client" in m["sides"]]
    index = {"formatVersion": 1, "game": "minecraft", "versionId": version,
             "name": "WinterTown " + version, "dependencies": lock["dependencies"],
             "files": files}
    content = {"modrinth.index.json": json.dumps(index, indent=2).encode("utf-8")}
    for path in sorted(LANG.rglob("*")):
        if path.is_file() and path.suffix in (".json", ".mcmeta"):
            entry = "overrides/" + path.relative_to(ROOT / "client").as_posix()
            content[entry] = path.read_text("utf-8").encode("utf-8")
    out = ROOT / "dist" / f"WinterTown-{version}.mrpack"
    out.parent.mkdir(exist_ok=True)
    temp = out.with_suffix(".tmp")
    with zipfile.ZipFile(temp, "w") as archive:
        for name, data in content.items():
            archive.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(temp) as archive:
        require(archive.testzip() is None and json.loads(archive.read("modrinth.index.json")) == index,
                "Invalid archive")
    temp.replace(out)
    print(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["check", "build"])
    parser.add_argument("--version", default="0.1.0-dev")
    args = parser.parse_args()
    require(re.fullmatch(r"\d+\.\d+\.\d+(-[a-z0-9.-]+)?", args.version), "Invalid version")
    data = read_json(ROOT / "versions.lock.json")
    sides = validate_lock(data)
    count = validate_content()
    print(f"OK: {len(sides['client'])} client, {len(sides['server'])} server, {count} advancements")
    if args.command == "build":
        build(data, args.version)
