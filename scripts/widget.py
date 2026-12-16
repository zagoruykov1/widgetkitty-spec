# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema>=4.18,<5", "segno>=1.6,<2"]
# ///
"""Offline authoring tools. File operations never replace the user's work."""
import argparse
import base64
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT / "native"
if not NATIVE.exists() and ROOT.parent.name == "Skills" and (ROOT / "Schemas").is_symlink():
    NATIVE = ROOT.parents[1]
LIMIT = 32768
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


def unique(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("Duplicate key in JSON")
    return result


def read(path, limit):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > limit:
        raise ValueError(f"Expected a regular file up to {limit} bytes")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("File too large")
    return data


def encode(value, pretty=False):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True,
                      indent=2 if pretty else None, separators=None if pretty else (",", ":")).encode()


def write(path, data):
    with path.open("xb") as stream:
        stream.write(data)


def load(path):
    if path.is_symlink():
        raise ValueError("Symlinks are unsupported")
    folder = path.is_dir()
    data = read(path / "widget.json" if folder else path, LIMIT * 2)
    obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    if type(obj) is not dict:
        raise ValueError("Expected a JSON object")
    if "packageVersion" in obj:
        if folder or set(obj) != {"packageVersion", "widget", "assets"} or type(obj["packageVersion"]) is not int or obj["packageVersion"] != 1:
            raise ValueError("Invalid WidgetKitty package")
        assets, obj = obj["assets"], obj["widget"]
        if type(obj) is not dict or type(assets) is not dict or "images" in obj:
            raise ValueError("Invalid source or asset map")
        if assets:
            obj["images"] = assets
    elif len(data) > LIMIT:
        raise ValueError("Source exceeds 32 KiB")
    if folder:
        assets = path / "assets"
        if assets.is_symlink() or "images" in obj:
            raise ValueError("Folder projects use an assets directory only")
        if assets.exists():
            for asset in assets.iterdir():
                if not NAME.fullmatch(asset.stem) or asset.suffix not in (".png", ".svg"):
                    raise ValueError("Use lowercase asset IDs with .png or .svg")
                images = obj.setdefault("images", {})
                if len(images) >= 12 or asset.stem in images:
                    raise ValueError("Too many assets or duplicate asset ID")
                images[asset.stem] = (read(asset, 8192).decode() if asset.suffix == ".svg"
                                      else base64.b64encode(read(asset, 16384)).decode())
    return obj


def check(obj):
    if len(encode(obj)) > LIMIT:
        raise ValueError("Assembled source exceeds 32 KiB")
    schema = json.loads((ROOT / "Schemas/widget.schema.json").read_text())
    error = next(Draft202012Validator(schema).iter_errors(obj), None)
    if error:
        raise ValueError(f"{error.json_path}: check {error.validator} against widget.schema.json")
    for value in obj.get("images", {}).values():
        if value.startswith("<svg"):
            if len(value.encode()) > 8192:
                raise ValueError("SVG exceeds 8 KiB")
        else:
            raw = base64.b64decode(value, validate=True)
            if len(raw) > 16384 or not raw.startswith(b"\x89PNG\r\n\x1a\n"):
                raise ValueError("Invalid PNG")
    images, sprites = obj.get("images", {}), obj.get("sprites", {})
    slots = images.keys() | sprites.keys()
    if len(slots) > 12 or images.keys() & sprites.keys():
        raise ValueError("Use up to 12 distinct image and sprite IDs")
    for sprite in sprites.values():
        field = obj.get("state", {}).get(sprite["field"])
        if not field or len(sprite["frames"]) != field["maximum"] + 1 or any(k not in images for k in sprite["frames"]):
            raise ValueError("Provide one image per sprite state, including zero")
    actions = obj.get("actions", {})
    timers = [a["timer"] for a in actions.values() if "timer" in a]
    options = {p["key"]: p for p in obj.get("preferences", [])}
    if len(options) != len(obj.get("preferences", [])):
        raise ValueError("Duplicate preference key")
    for option in options.values():
        if option["type"] == "integer":
            low, high = option["minimum"], option["maximum"]
            if high - low > 1439 or not low <= int(option["value"]) <= high:
                raise ValueError("Invalid integer preference range or value")
        if option["type"] in ("choice", "image") and option["value"] not in option["choices"]:
            raise ValueError("Preference value must be one of its choices")
        if option["type"] == "image" and not slots.issuperset(option["choices"]):
            raise ValueError("Undefined artwork in image choices")

    def check_artwork(key):
        if key.startswith("@"):
            if options.get(key[1:], {}).get("type") != "image":
                raise ValueError("Undefined image preference")
        elif key not in slots:
            raise ValueError("Undefined artwork")

    if "backdrop" in obj:
        check_artwork(obj["backdrop"])
    for timer in timers:
        if "minutesOption" in timer:
            opt = options.get(timer["minutesOption"], {})
            if opt.get("type") != "integer" or opt["minimum"] < 1 or opt["maximum"] > 1440:
                raise ValueError("Choose an integer preference within 1–1440 minutes")
    declared = [timer["key"] for timer in timers if "seconds" in timer or "minutesOption" in timer]
    if len(declared) > 8 or len(set(declared)) != len(declared) or any(t["key"] not in declared for t in timers):
        raise ValueError("Declare one duration per timer, up to eight timers")
    for key, rule in actions.items():
        if "refresh" in rule and obj.get("sources", {}).get(rule["refresh"]["source"], {}).get("type") != "http":
            raise ValueError(f"actions.{key}.refresh requires a declared HTTP source")

    def check_timer_inputs(value):
        if isinstance(value, dict):
            if "reading" in value and value.get("timer") not in declared:
                raise ValueError("Timer reading requires a declared duration")
            for child in value.values():
                check_timer_inputs(child)
        elif isinstance(value, list):
            for child in value:
                check_timer_inputs(child)

    count = 0

    def visit(node, depth, multiplier):
        nonlocal count, masks
        count += multiplier
        if depth > 8 or count > 64:
            raise ValueError("Maximum eight levels and 64 expanded nodes")
        if node.get("board", {}).get("kind") == "fifteen" and obj["supportedFamilies"] != ["large"]:
            raise ValueError("Fifteen requires a Large-only layout")
        if "motion" in node:
            masks += multiplier
            if masks > 4 or node["motion"]["timer"] not in declared:
                raise ValueError("Choose a declared timer and at most four image masks per layout")
        if node["type"] == "timer" and node["value"] not in declared:
            raise ValueError("Timer node requires a declared duration")
        if "action" in node and node["action"] not in actions:
            raise ValueError("Undefined action")
        if node["type"] == "image" and not node["value"].startswith("iVBORw0KGgo"):
            check_artwork(node["value"])
        for child in node.get("children", []):
            visit(child, depth + 1, multiplier * node.get("rows", {}).get("limit", 1))

    for key in ["layout", "mediumLayout", "largeLayout", "extraLargeLayout"]:
        if key in obj:
            masks = 0
            check_timer_inputs(obj[key])
            visit(obj[key], 1, 1)


def package(obj):
    source = obj.copy()
    assets = source.pop("images", {})
    return encode({"packageVersion": 1, "widget": source, "assets": assets})


def native(command, path, *args):
    subprocess.run(["swift", "run", "--package-path", str(NATIVE), "widget-native",
                    command, str(path.absolute()), *args], check=True)


def qr(obj, output):
    import segno
    payload = "WK1:" + base64.b64encode(zlib.compress(encode(obj), wbits=-15)).decode()
    parts = [payload]
    if len(payload) > 2800:
        digest = hashlib.sha256(payload.encode()).hexdigest()[:24]
        chunks = [payload[i:i + 1800] for i in range(0, len(payload), 1800)]
        parts = [f"WK2:{digest}:{i}:{len(chunks)}:{part}" for i, part in enumerate(chunks, 1)]
    output.mkdir()
    for i, part in enumerate(parts, 1):
        segno.make_qr(part, error="L" if len(part) > 2250 else "M").save(
            str(output / f"{i:02d}-of-{len(parts):02d}.png"), scale=6, border=4)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portable", action="store_true", help="Skip the native macOS check")
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init")
    init.add_argument("id")
    init.add_argument("output", type=Path)
    init.add_argument("--example", default="year-progress",
                      choices=sorted(f.stem for f in (ROOT / "Examples").glob("*.json")))
    for name in ["validate", "pack", "unpack", "qr", "preview", "push"]:
        cmd = commands.add_parser(name)
        cmd.add_argument("input", type=Path)
        if name not in ("validate", "push"):
            cmd.add_argument("output", type=Path)
        if name == "preview":
            cmd.add_argument("--size", default="small", choices=["small", "medium", "large", "extraLarge"])
            cmd.add_argument("--dark", action="store_true")
    args = parser.parse_args()
    action = args.command
    if action == "init":
        if not NAME.fullmatch(args.id):
            raise ValueError("Use a lowercase widget ID")
        obj = load(ROOT / "Examples" / (args.example + ".json"))
        obj.update(id=args.id, name=args.id.replace("-", " ").title()[:48])
    else:
        obj = load(args.input)
    check(obj)
    local = not args.portable and sys.platform == "darwin" and shutil.which("swift") and (NATIVE / "Package.swift").is_file()
    if action in ("preview", "push") and not local:
        raise ValueError("This command needs macOS, Swift 6 and the bundled native sources")
    if local:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / (obj["id"] + ".widgetkitty")
            write(path, package(obj))
            if action == "preview":
                native("preview", path, str(args.output.absolute()), args.size, "dark" if args.dark else "light")
            else:
                native("push" if action == "push" else "validate", path)
    print("Schema and native checks passed" if local else "Schema checks passed. Native validation pending.")
    if action == "init":
        formatted = encode(obj, pretty=True)
        write(args.output, formatted if len(formatted) <= LIMIT else encode(obj))
    elif action == "pack":
        write(args.output, package(obj))
    elif action == "unpack":
        assets = obj.pop("images", {})
        args.output.mkdir()
        (args.output / "assets").mkdir()
        source = encode(obj, pretty=True)
        write(args.output / "widget.json", source if len(source) <= LIMIT else encode(obj))
        for key, value in assets.items():
            if not NAME.fullmatch(key):
                raise ValueError("Invalid asset ID")
            svg = value.startswith("<svg")
            write(args.output / "assets" / (key + (".svg" if svg else ".png")),
                  value.encode() if svg else base64.b64decode(value, validate=True))
    elif action == "qr":
        qr(obj, args.output)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RecursionError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
