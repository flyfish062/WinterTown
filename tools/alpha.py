"""Validate or stage a local WinterTown alpha. No redistribution or downloads."""
import argparse
import re
import shutil
from graphlib import TopologicalSorter
from pathlib import Path

from pack import DATA, LANG, ROOT, SHARED_CONFIGS, read_json, require, validate_lock
from prepare import PROPERTIES, verify

ALPHA = ROOT / "alpha"
BOOK = ALPHA / "config/ftbquests/quests"
ART = ROOT / "client/resourcepacks/WinterTown-Quests-Art"
DIMENSIONS = {
    "a01": "eternal_starlight:starlight", "a02": "aether:the_aether",
    "a03": "undergarden:undergarden", "a04": "twilightforest:twilight_forest",
}
CHAPTERS = {*DIMENSIONS, "g00", "b00", "c01", "c02", "l01", "l02", "l03", "l04", "l05"}
ADDONS = {"ftb-library-forge-2001.2.9.jar", "ftb-teams-forge-2001.3.2.jar",
          "ftb-quests-forge-2001.4.18.jar", "EternalStarlight-0.9.2.jar"}


def check_book(book=BOOK):
    """Keep a JSON-compatible SNBT subset so CI can check the graph without a game."""
    data = read_json(book / "data.snbt")
    require(data["version"] == 13 and data["default_consume_items"] is False
            and data["default_autoclaim_rewards"] == "disabled", "Unsafe defaults")
    ids = set()

    def register(obj):
        code = obj["id"]
        require(re.fullmatch("[0-7][0-9A-F]{15}", code) and int(code, 16) > 1
                and code not in ids, f"Invalid or duplicate ID: {code}")
        ids.add(code)
        return code

    groups = read_json(book / "chapter_groups.snbt")["chapter_groups"]
    require(len(groups) == 3, "Expected three custom groups")
    adventure, life, collection = map(register, groups)
    group_for = {"a": adventure, "b": adventure, "l": life, "c": collection, "g": ""}
    files = sorted((book / "chapters").glob("*.snbt"))
    require({p.stem for p in files} == CHAPTERS, "Unexpected chapter files")
    entries, links = set(), []
    count = 0
    for path in files:
        ch = read_json(path)
        register(ch)
        name = path.stem
        require(ch["filename"] == name, f"Filename drift: {name}")
        require(ch["group"] == group_for[name[0]], name)
        images = ch.get("images", [])
        require(len(images) == 1, f"Expected one background: {name}")
        image = images[0]["image"]
        require(re.fullmatch(rf"wintertown:textures/quests/bg/bg_{name}_[a-z0-9_]+\.png", image)
                and (ART / "assets" / image.replace(":", "/")).is_file(),
                f"Invalid background: {image}")
        if name == "b00":
            graph = {q["id"]: q.get("dependencies", []) for q in ch["quests"]}
            for key, parents in graph.items():
                require(isinstance(parents, list) and set(parents) <= graph.keys()
                        and len(set(parents)) == len(parents), f"Invalid B00 dependencies: {key}")
            TopologicalSorter(graph).prepare()  # CycleError is a ValueError.
            require(sum(map(len, graph.values())) == 13, "Expected 13 B00 dependencies")
        positions = set()
        if name == "g00":
            for link in ch["quest_links"]:
                register(link)
                links.append(link["linked_quest"])
                xy = link["x"], link["y"]
                require(xy not in positions, "Overlapping links")
                positions.add(xy)
        else:
            entries.add(ch["quests"][0]["id"])
        for q in ch["quests"]:
            key = register(q)
            count += 1
            xy = q["x"], q["y"]
            require(xy not in positions and q["tasks"] and q["description"]
                    and re.search("[\u4e00-\u9fff]", q["title"]), f"Invalid quest: {key}")
            positions.add(xy)
            require(name == "b00" or "dependencies" not in q, f"Unexpected dependencies: {key}")
            require("rewards" not in q and "can_repeat" not in q,
                    f"Unexpected gate or reward: {key}")
            for task in q["tasks"]:
                register(task)
                kind = task["type"]
                require(kind in {"item", "dimension", "checkmark"}, key)
                if kind == "dimension":
                    require(name in DIMENSIONS and task[kind] == DIMENSIONS[name], key)
                if kind == "item":
                    require(task["consume_items"] is False and task["item"] != "minecraft:boat"
                            and re.fullmatch(r"[a-z0-9_]+:[a-z0-9_]+", task["item"]), key)
    require(len(links) == len(entries) == 12 and set(links) == entries, "Broken G00 navigation")
    require(count == 433 and len(ids) == 907, "Unexpected quest or ID count")
    return count


def inventory(side):
    base = read_json(ROOT / "versions.lock.json")
    validate_lock(base)
    extra = read_json(ALPHA / "versions.lock.json")
    require(extra["dependencies"] == base["dependencies"], "Incompatible base")
    require({m["filename"] for m in extra["mods"]} == ADDONS, "Unexpected alpha mod set")
    rows = {Path(m["path"]).name: (m["hashes"]["sha512"], m["fileSize"])
            for m in base["mods"] if side in m["sides"]}
    for m in extra["mods"]:
        name = m["filename"]
        require(re.fullmatch(r"[A-Za-z0-9_.+-]+\.jar", name) and name not in rows
                and m["sides"] == ["client", "server"] and m["fileSize"] > 0
                and re.fullmatch("[a-f0-9]{128}", m["sha512"]), f"Invalid extra: {name}")
        rows[name] = (m["sha512"], m["fileSize"])
    require(len(rows) == {"client": 56, "server": 53}[side], "Review mod count")
    return rows


def verify_mods(side, folder):
    rows = inventory(side)
    found = {p.name for p in folder.iterdir() if p.suffix.lower() == ".jar"}
    require(found == rows.keys(), f"Unexpected or missing JARs: {sorted(found ^ rows.keys())}")
    for name, (sha, size) in rows.items():
        verify(folder / name, "sha512", sha, size)


def stage(side, mods, dest):
    """Build a fresh private game directory from previously acquired files."""
    check_book()
    require(not dest.exists(), f"Use a new directory: {dest}")
    verify_mods(side, mods)
    dest.mkdir(parents=True)
    (dest / "mods").mkdir()
    for name in inventory(side):
        shutil.copyfile(mods / name, dest / "mods" / name)
    verify_mods(side, dest / "mods")
    configs = list(SHARED_CONFIGS)
    if side == "server":
        configs.append("config/readyplayerfun-common.toml")
    for rel in configs:
        (dest / rel).parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / "server" / rel, dest / rel)
    shutil.copytree(BOOK, dest / "config/ftbquests/quests")
    if side == "client":
        shutil.copytree(LANG, dest / "resourcepacks" / LANG.name)
        shutil.copyfile(ALPHA / "options.txt", dest / "options.txt")
    else:
        properties = PROPERTIES.replace("level-name=WinterTest", "level-name=WinterTownTrial")
        properties = properties.replace("server-port=25585", "server-port=25673")
        with (dest / "server.properties").open("x", encoding="ascii") as out:
            out.write(properties + "level-seed=20261224\n")
        shutil.copytree(DATA, dest / "WinterTownTrial/datapacks/wintertown")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side", choices=["client", "server"])
    parser.add_argument("mods", type=Path, help="Local directory with the exact JARs for this side")
    parser.add_argument("--stage", type=Path, help="New private directory, without Java or Forge")
    args = parser.parse_args()
    if args.stage:
        stage(args.side, args.mods, args.stage)
    else:
        verify_mods(args.side, args.mods)
    print(f"Verified {len(inventory(args.side))} {args.side} mods and {check_book()} source quests")
