"""Prepare an isolated development instance without accepting any agreements."""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import NamedTemporaryFile

from pack import ROOT, SHARED_CONFIGS, read_json, require, validate_content, validate_lock, validate_mods_doc

FORGE = "1.20.1-47.4.32"
INSTALLER = f"forge-{FORGE}-installer.jar"
INSTALL_URL = f"https://maven.minecraftforge.net/net/minecraftforge/forge/{FORGE}/{INSTALLER}"
INSTALL_SHA256 = "bb9c8b89d6ec14ada5b9c7bd46c9465f6cda655e6dac5a9dd4ebf0d53d0c88c3"
SERVER = ROOT / "server"
ARGS = f"libraries/net/minecraftforge/forge/{FORGE}/" + (
    "win_args.txt" if os.name == "nt" else "unix_args.txt"
)
PROPERTIES = """server-ip=127.0.0.1
server-port=25585
motd=WinterTown Local Test
max-players=5
online-mode=true
white-list=true
enforce-whitelist=true
enable-rcon=false
enable-query=false
enable-command-block=false
spawn-protection=0
view-distance=6
simulation-distance=5
level-name=WinterTest
difficulty=normal
pvp=false
"""


def verify(path, algorithm, expected, size):
    if size is not None:
        require(path.stat().st_size == size, f"Wrong size: {path}")
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, algorithm).hexdigest()
    require(expected == digest, f"Hash mismatch: {path}")


def fetch(path, url, digest, size=None, algorithm="sha512"):
    """Never replace an existing file with a different hash."""
    if path.exists():
        verify(path, algorithm, digest, size)
        return
    path.parent.mkdir(exist_ok=True, parents=True)
    request = urllib.request.Request(url, headers={"User-Agent": "WinterTown-dev/0.1"})
    for attempt in range(3):
        tmp = None
        try:
            with NamedTemporaryFile(dir=path.parent, delete=False, suffix=".part") as output:
                tmp = Path(output.name)
                with urllib.request.urlopen(request, timeout=60) as response:
                    shutil.copyfileobj(response, output)
            verify(tmp, algorithm, digest, size)
            if path.exists():
                verify(path, algorithm, digest, size)
            else:
                tmp.rename(path)
            print(f"Verified {path.name}", flush=True)
            return
        except (OSError, ValueError) as error:
            if attempt == 2:
                raise RuntimeError(f"Download failed for {url}: {error}") from error
            time.sleep(2 ** attempt)
        finally:
            if tmp is not None:
                tmp.unlink(missing_ok=True)


def java17():
    home = os.environ.get("JAVA_HOME")
    exe = "java.exe" if os.name == "nt" else "java"
    java = str(Path(home) / "bin" / exe) if home else shutil.which(exe)
    require(java, "Install Java 17 and set JAVA_HOME")
    info = subprocess.run([java, "-version"], stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=True).stdout
    require(re.search(rb'version "17[."]', info), "Set JAVA_HOME to Java 17")
    return java


def prepare_mods(mods, side):
    base = ROOT / side
    rows = [m for m in mods if side in m["sides"]]
    extra = {p.name for p in (base / "mods").glob("*.jar")} - {
        Path(m["path"]).name for m in rows
    }
    require(not extra, f"Move unlisted JARs outside the test instance first: {sorted(extra)}")

    def install(m):
        fetch(base / m["path"], m["downloads"][0], m["hashes"]["sha512"], m["fileSize"])

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(install, rows))
    print(f"{len(rows)} {side} mods verified")


def prepare_server(java):
    if not (SERVER / ARGS).is_file():
        jar = ROOT / ".cache" / INSTALLER
        fetch(jar, INSTALL_URL, INSTALL_SHA256, algorithm="sha256")
        subprocess.run([java, "-Xmx512M", "-jar", str(jar), "--installServer"],
                       cwd=SERVER, check=True)
    require((SERVER / ARGS).is_file(), "Incomplete Forge installation")
    props = SERVER / "server.properties"
    if not props.exists():
        with props.open("x", encoding="ascii") as stream:
            stream.write(PROPERTIES)
    print("Review server.properties and https://www.minecraft.net/eula before launch.")
    print("This tool does not edit eula.txt or start the game.")


def sync_client_configs():
    for rel in SHARED_CONFIGS:
        src = ROOT / "server" / rel
        dst = ROOT / "client" / rel
        dst.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(src, dst)
    print(f"{len(SHARED_CONFIGS)} shared client configs synced")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("side", choices=["client", "server"])
    side = parser.parse_args().side
    lock = read_json(ROOT / "versions.lock.json")
    validate_lock(lock)
    validate_mods_doc(lock)
    validate_content()
    java = java17() if side == "server" else None
    prepare_mods(lock["mods"], side)
    if side == "client":
        sync_client_configs()
    else:
        prepare_server(java)


if __name__ == "__main__":
    main()
