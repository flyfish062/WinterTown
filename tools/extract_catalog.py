"""Export the Forge registry snapshot and cross-reference the exact installed resources."""
import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
import re
import struct
import zipfile
import tomllib

from v04 import ROOT, check, require


def registry(level):
    """Read only Forge's named compound and counted key/integer lists (1.20.1)."""
    data = gzip.decompress(level.read_bytes())
    out = {}
    for kind in ("item", "block", "entity_type"):
        key = b"minecraft:" + kind.encode()
        marker = b"\x0a" + struct.pack(">H", len(key)) + key
        start = data.index(marker) + len(marker)
        pos = data.index(b"\x09\x00\x03ids\x0a", start) + 7
        count = struct.unpack_from(">I", data, pos)[0]
        pos += 4
        ids = set()
        for _ in range(count):
            require(data[pos:pos+4] == b"\x08\x00\x01K", f"Unsupported NBT at {pos}")
            size = struct.unpack_from(">H", data, pos + 4)[0]
            ids.add(data[pos+6:pos+6+size].decode("ascii"))
            pos += size + 6
            require(data[pos:pos+4] == b"\x03\x00\x01V" and data[pos+8] == 0, kind)
            pos += 9
        require(len(ids) == count and count > 100, kind)
        out[kind] = ids
    return out



BOSSES = {
    "aether": "slider valkyrie_queen sun_spirit",
    "undergarden": "forgotten_guardian",
    "twilightforest": "naga lich minoshroom hydra knight_phantom ur_ghast alpha_yeti snow_queen",
    "eternal_starlight": "the_gatekeeper starlight_golem lunar_monstrosity permafrost",
}
BOSS_IDS = {f"{ns}:{n}" for ns, group in BOSSES.items() for n in group.split()}
WEAPON = re.compile(
    r"(?:^|_)(?:\w*sword|\w*bow|battleaxe|axe|blade|spear|scythe|scepter|lance|"
    r"dagger|knife|slingshot|dart_shooter|hammer|glaive|boomerang|trident|cleaver|"
    r"shuriken|javelin|halberd|blowpipe|staff|flail|sickle|club|mace|bomb|"
    r"block_and_chain|living_arm|moonworm_queen|peacock_feather_fan|triple_bow)$"
)


def walk(obj):
    if isinstance(obj, list):
        for value in obj:
            yield from walk(value)
    elif isinstance(obj, dict):
        yield obj
        for value in obj.values():
            yield from walk(value)


def resources(folder):
    owners, lang, tags, loot = {}, {}, defaultdict(set), defaultdict(set)
    assets, relics = set(), {}
    failed = []
    for path in sorted(folder.glob("*.jar")):
        with zipfile.ZipFile(path) as z:
            if "META-INF/mods.toml" in z.namelist():
                info = tomllib.loads(z.read("META-INF/mods.toml").decode("utf-8-sig"))
                for mod in info["mods"]:
                    owners[mod["modId"]] = path.name
            for key in z.namelist():
                if ("/items/relics/" in key or "/rarcompat/items/" in key) and key.endswith("Item.class"):
                    stem = key.split("/")[-1][:-10]
                    ns = "artifacts" if "/rarcompat/" in key else "relics"
                    rid = ns + ":" + re.sub(r"(?<!^)(?=[A-Z])", "_", stem).lower()
                    relics[rid] = path.name + "!" + key
                if not key.endswith(".json"):
                    continue
                if key.startswith("assets/"):
                    assets.add(key)
                tag = re.fullmatch(r"data/([^/]+)/tags/items/(.+)\.json", key)
                table = re.fullmatch(r"data/([^/]+)/loot_tables/(.+)\.json", key)
                if not (tag or table or key.endswith("/lang/zh_cn.json")):
                    continue
                try:
                    obj = json.loads(z.read(key))
                except (ValueError, UnicodeError):
                    failed.append([path.name, key])
                    continue
                if tag:
                    name = ":".join(tag.groups())
                    for entry in obj.get("values", []):
                        value = entry if isinstance(entry, str) else entry.get("id")
                        if value:
                            tags[name].add(value)
                elif table:
                    ns, loc = table.groups()
                    if (ns + ":" + loc.split("/")[-1] in BOSS_IDS and
                            loc.startswith(("entities/", "bosses/")) or
                            ns == "aether" and loc.startswith("chests/dungeon/") or
                            ns == "twilightforest" and loc in
                            {"chests/stronghold_boss", "chests/darktower_boss"}):
                        for entry in walk(obj):
                            if entry.get("type") in ("item", "minecraft:item"):
                                loot[entry["name"]].add(key)
                elif re.fullmatch(r"assets/[^/]+/lang/zh_cn.json", key):
                    for k, value in obj.items():
                        if isinstance(value, str) and value.strip():
                            if k not in lang or key.split("/")[1] in k.split(".")[:2]:
                                lang[k] = (value, path.name + "!" + key)
    for f in (ROOT / "client/resourcepacks/WinterTown-ZH/assets").glob("*/lang/zh_cn.json"):
        for key, value in json.loads(f.read_bytes()).items():
            lang[key] = (value, f.relative_to(ROOT).as_posix())
    return owners, lang, tags, loot, assets, relics, failed


def categories(tags, ids):
    labels, evidence = defaultdict(set), defaultdict(set)

    def expand(name, visited):
        if name in visited:
            return
        visited.add(name)
        for value in tags[name]:
            if value.startswith("#"):
                yield from expand(value[1:], visited)
            elif value in ids:
                yield value

    for tag in sorted(tags):
        if (tag.startswith(("curios:", "aether:accessories", "artifacts:slot/"))
                or tag == "eternal_starlight:accessories"):
            cat = "饰品"
        elif tag == "tconstruct:parts":
            cat = "匠魂部件"
        elif tag in {"tconstruct:modifiable/multipart", "tconstruct:modifiable"}:
            cat = "匠魂工具装备"
        elif re.search(r"[:/](?:swords|tools/(?:bows|crossbows|tridents|melee_weapons|ranged_weapons)|"
                       r"modifiable/(?:melee/weapon|ranged)|(?:heavy|light|medium|runic)_weapons)$", tag):
            cat = "武器"
        else:
            continue
        for value in expand(tag, set()):
            labels[value].add(cat)
            evidence[value].add("#" + tag)
    return labels, evidence


def extract(server):
    folder = server / "mods"
    files = check("server", folder)
    require(files == json.loads((server / "sha512.json").read_bytes()), "Staging mismatch")
    log = (server / "console.log").read_text("utf8", errors="replace")
    process = json.loads((server / "process.json").read_bytes())
    require(process.get("exit") == 0 and "stop" in process["sent"] and
            all(mark in log for mark in ("Done (", "Stopping server", "All dimensions are saved")),
            "Need a clean server stop")
    reg = registry(server / "WinterTownTrial/level.dat")
    require(BOSS_IDS <= reg["entity_type"], str(BOSS_IDS - reg["entity_type"]))
    owners, lang, tags, loot, assets, relics, failed = resources(folder)
    labels, evidence = categories(tags, reg["item"])
    rows = []
    for kind, values in reg.items():
        for rid in sorted(values):
            ns, name = rid.split(":")
            if ns in {"minecraft", "forge"}:
                continue
            require(ns in owners, rid)
            key = ("entity" if kind == "entity_type" else kind) + "." + ns + "." + name.replace("/", ".")
            if kind == "item" and key not in lang and rid in reg["block"]:
                key = "block." + ns + "." + name.replace("/", ".")
            zh, source = lang.get(key, (None, None))
            cat, proof = set(), set()
            if kind == "item":
                cat.update(labels[rid])
                if rid in relics:
                    cat.add("遗物")
                    proof.add(relics[rid])
                if rid in {"tconstruct:fake_ingot", "tconstruct:fake_storage_block"}:
                    cat.discard("匠魂部件")
                    cat.add("占位物品")
                proof.update(evidence[rid])
                model = f"assets/{ns}/models/item/{name}.json"
                if model in assets:
                    proof.add(model)
                if ns in BOSSES and WEAPON.search(name) and "饰品" not in cat:
                    cat.add("武器")
                    proof.add("ID 后缀筛选")
                if ns in {"tconstruct", "tinkers_things"} and name in {
                    "shuriken", "javelin", "throwing_axe", "blowpipe", "halberd",
                    "quartz_shuriken", "flint_shuriken", "swasher", "shortbow"
                }:
                    cat.add("武器")
                if rid in {"aether:hammer_of_kingbdogz", "relics:shadow_glaive"}:
                    cat.add("武器")
                if rid in {"tinkers_things:large_repair_kit", "tinkers_things:shield_plating"}:
                    cat.add("匠魂部件")
                for path in loot[rid]:
                    cat.add("宝箱候选" if "/chests/" in path else "首领掉落表")
                    proof.add(path)
                if rid in reg["block"]:
                    cat.add("方块物品")
            elif kind == "entity_type" and rid in BOSS_IDS:
                cat.add("首领")
            elif kind == "entity_type" and rid in {"twilightforest:plateau_boss", "undergarden:masticator"}:
                cat.add("未核实可挑战")
            elif kind == "block":
                state = f"assets/{ns}/blockstates/{name}.json"
                if state in assets:
                    proof.add(state)
            rows.append(dict(id=rid, registry=kind, category=sorted(cat), jar=owners[ns],
                             key=key, zh_cn=zh, languageSource=source, evidence=sorted(proof)))
    return dict(jars=files, registryCounts={k: len(v) for k, v in reg.items()},
                skippedResources=failed, rows=rows)


def export(data, out):
    out.mkdir(parents=True, exist_ok=False)
    rows = data["rows"]
    counts = Counter(c for row in rows for c in row["category"])
    counts["总行数"] = len(rows)
    counts["有简中键"] = sum(bool(row["zh_cn"]) for row in rows)
    counts["未命中"] = len(rows) - counts["有简中键"]
    data["summary"] = counts
    data["coverage"] = {}
    for row in rows:
        group = data["coverage"].setdefault(row["jar"], Counter())
        group[row["registry"]] += 1
        group["有简中键" if row["zh_cn"] else "未命中"] += 1
    lines = ["# 冬日小镇 0.4.0 · 专用服注册图鉴", "",
             "按 Forge level.dat 的物品、方块、实体三张表分别计数。排除 minecraft 与 forge 命名空间。"
             "同一 ID 可同时在物品表与方块表出现。分类可重叠，注册不保证生存可得。",
             "", " · ".join(f"{k} {v}" for k, v in counts.items()), "",
             "饰品依据 JAR 中槽位及配饰标签的递归正向引用，含兼容拓展的原始候选，不代表最终可佩戴槽位。"
             "武器按标签和冒险模组 ID 筛选，含多用途工具。掉落与宝箱按表内物品条目标记，不承诺必得。"
             "未命中表示 JAR 与 WinterTown-ZH 没有匹配的静态简中键，动态名称需客户端确认。"
             "资源路径、语言来源和完整 SHA-512 见同名 JSON。", ""]
    lines += ["## 分模组覆盖", "", "|来源|物品|方块|实体|有简中键|未命中|", "|---|---:|---:|---:|---:|---:|"]
    for jar, c in sorted(data["coverage"].items()):
        lines.append(f'|{jar}|{c["item"]}|{c["block"]}|{c["entity_type"]}|{c["有简中键"]}|{c["未命中"]}|')
    lines += ["", "## 注册明细", "", "|注册表|ID|简中|分类|来源 JAR|键|", "|---|---|---|---|---|---|"]
    for r in rows:
        zh = (r["zh_cn"] or "未命中").replace("|", "｜").replace("\n", " ")
        lines.append(f'|{r["registry"]}|{r["id"]}|{zh}|{"、".join(r["category"])}|{r["jar"]}|{r["key"]}|')
    (out / "catalog.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf8")
    (out / "catalog.md").write_text("\n".join(lines) + "\n", "utf8")
    print(dict(counts), "skipped", len(data["skippedResources"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("server", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    export(extract(args.server), args.out)
