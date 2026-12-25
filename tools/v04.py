"""Offline v0.4 overlay. Never start games or update an existing instance."""
import argparse
import json
import re
import shutil
import tempfile
from pathlib import Path

import alpha
from pack import ROOT, read_json, require, validate_content, validate_mods_doc
from prepare import verify

V04 = ROOT / "v04"
SIDES = ["client", "server"]


def inventory(side):
    base = read_json(ROOT / "versions.lock.json")
    rows = alpha.inventory(side)
    validate_mods_doc(base)
    validate_content()
    alpha.check_book()
    lock = read_json(V04 / "versions.lock.json")
    require(lock["version"] == "0.4.0" and lock["dependencies"] == base["dependencies"],
            "Review game versions")
    projects = {m["project"] for m in base["mods"]}
    ids = set()
    names = {n.casefold() for n in rows}
    for m in lock["mods"]:
        name = m["filename"]
        require(re.fullmatch(r"[A-Za-z0-9_+.\[\]-]+\.jar", name)
                and name.casefold() not in names and m["fileSize"] > 0
                and re.fullmatch("[a-f0-9]{128}", m["sha512"]), name)
        require(m["number"] and m["license"] and m["project"] not in projects
                and m["ids"] and not ids.intersection(m["ids"]), name)
        require(re.fullmatch(r"https://(modrinth\.com/mod/[\w.-]+/version/\w+|"
                             r"www\.curseforge\.com/minecraft/mc-mods/[\w-]+/files/\d+)",
                             m["source"]), name)
        require(m["sides"] == (["client"] if m["ids"] == ["simplytooltips"] else SIDES), name)
        names.add(name.casefold())
        projects.add(m["project"])
        ids.update(m["ids"])
        if side in m["sides"]:
            rows[name] = m["sha512"], m["fileSize"]
    require(not ids.intersection({"minecolonies", "structurize", "blockui", "domum_ornamentum",
                                  "multipiston", "tcintegrations", "animyth", "cataclysm",
                                  "mowziesmobs", "lightmanscurrency"}), "Excluded project")
    inherited = {"forge", "minecraft", "architectury", "create", "artifacts", "curios",
                 "farmersdelight", "flywheel", "ponder"}
    installed = inherited | {key for m in lock["mods"] if side in m["sides"] for key in m["ids"]}
    for m in lock["mods"]:
        if side in m["sides"]:
            for dep in m["dependencies"]:
                if dep["side"] in {"BOTH", side.upper()}:
                    require(dep["id"] in installed, f"Missing {dep['id']} for {m['filename']}")
        require(set(m["required"]) <= projects, m["filename"])
    require({"tconstruct", "twilightforest", "numismatics", "relics"} <= ids
            and len(rows) == {"client": 92, "server": 88}[side], "Review overlay")
    return rows


def check(side, folder):
    rows = inventory(side)
    found = {p.name for p in folder.iterdir() if p.suffix.lower() == ".jar"}
    require(found == rows.keys(), f"Unexpected or missing: {found ^ rows.keys()}")
    for name, (digest, size) in rows.items():
        verify(folder / name, "sha512", digest, size)
    return {name: digest for name, (digest, _) in rows.items()}


def _install_quest_art(dest):
    """Extend the alpha template only inside a freshly staged v0.4 client."""
    art = alpha.ART
    require((art / "pack.mcmeta").is_file(), "Missing quest art pack metadata")
    options = dest / "options.txt"
    lines = options.read_text("utf8").splitlines()
    keys = [i for i, line in enumerate(lines) if line.startswith("resourcePacks:")]
    require(len(keys) == 1, "Expected one resourcePacks setting")
    index = keys[0]
    enabled = json.loads(lines[index].partition(":")[2])
    require(isinstance(enabled, list) and all(isinstance(p, str) for p in enabled),
            "Invalid resourcePacks setting")
    entry = "file/" + art.name
    if entry not in enabled:
        enabled.append(entry)
    lines[index] = "resourcePacks:" + json.dumps(enabled, separators=(",", ":"))
    shutil.copytree(art, dest / "resourcepacks" / art.name)
    pending = options.with_suffix(".new")
    with pending.open("x", encoding="utf8") as output:
        output.write("\n".join(lines) + "\n")
    pending.replace(options)


def stage(side, cache, dest):
    rows = inventory(side)
    require(not dest.exists(), "Use an unused directory")
    for name, (digest, size) in rows.items():
        verify(cache / name, "sha512", digest, size)
    # Reuse alpha staging, including its exact-set check, on just the inherited subset.
    with tempfile.TemporaryDirectory() as temp:
        for name in alpha.inventory(side):
            shutil.copyfile(cache / name, Path(temp) / name)
        alpha.stage(side, Path(temp), dest)
    for name in rows.keys() - alpha.inventory(side).keys():
        shutil.copyfile(cache / name, dest / "mods" / name)
    if side == "server":
        shutil.copytree(V04 / "wintertown_create", dest / "WinterTownTrial/datapacks/wintertown_create")
    else:
        _install_quest_art(dest)
        shutil.copytree(V04 / "wintertown_create", dest / "datapacks/wintertown_create")
    manifest = check(side, dest / "mods")
    (dest / "sha512.json").write_text(json.dumps(manifest, indent=2) + "\n", "utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", *SIDES])
    parser.add_argument("mods", nargs="?", type=Path)
    parser.add_argument("--stage", type=Path)
    args = parser.parse_args()
    if args.action == "check":
        for side in SIDES:
            print(side, len(inventory(side)))
    elif not args.mods:
        parser.error("Specify a local mods directory or cache")
    elif args.stage:
        stage(args.action, args.mods, args.stage)
        print("Verified", args.stage)
    else:
        print("Verified", len(check(args.action, args.mods)), args.action)
