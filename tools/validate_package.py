"""Validate repository content/skill, optionally build the versioned ZIP (stdlib only)."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "roblox-core"
MANIFEST = ROOT / "MANIFEST.json"

def require(test, message):
    if not test:
        raise ValueError(message)

def content_hashes():
    return {
        p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(ROOT.rglob("*"))
        if p.is_file() and not any(part in {".git", ".github", "__pycache__"} for part in p.relative_to(ROOT).parts)
        and p != MANIFEST and p.suffix != ".zip"
    }

def local_links(p):
    text = p.read_text(encoding="utf-8")
    for match in re.finditer(r"\]\(([^()\s]+)\)", text):
        link = match.group(1)
        if link.startswith(("#", "http://", "https://", "mailto:")):
            continue
        path = unquote(link.split("#", 1)[0])
        if path:
            yield (p.parent / path).resolve(), link

def validate():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    require(re.fullmatch(r"\d+\.\d+\.\d+", m["version"]), "Invalid version")
    expected = content_hashes()
    require(m["files"] == len(expected), "Manifest count mismatch")
    require(m["sha256"] == expected, "Manifest paths or hashes mismatch")
    entries = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("SKILL.md") if ".git" not in p.parts)
    require(entries == ["roblox-core/SKILL.md"], f"Unexpected skill entry points: {entries}")
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"^---\nname: roblox-core\ndescription: ([^\n]+)\n---\n", body)
    require(front is not None and 0 < len(front.group(1)) <= 1024, "Invalid skill frontmatter")
    require(len(body.splitlines()) < 500, "Skill body exceeds 500 lines")
    metadata = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
    require('display_name: "Roblox Core"' in metadata and "$roblox-core" in metadata, "Metadata mismatch")
    require("allow_implicit_invocation: true" in metadata, "Implicit invocation policy mismatch")
    refs = set(p.resolve() for p in (SKILL / "references").rglob("*.md"))
    require(refs, "Missing references")
    count = 0
    direct = set()
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts:
            continue
        for dest, link in local_links(p):
            require(dest.is_relative_to(ROOT), f"Link escapes repository: {p}: {link}")
            require(dest.exists(), f"Broken link: {p.relative_to(ROOT)}: {link}")
            count += 1
            if p == SKILL / "SKILL.md":
                direct.add(dest)
    require(refs <= direct, f"References not directly discoverable: {sorted(str(p.relative_to(ROOT)) for p in refs-direct)}")
    mapped = {dest for dest, _ in local_links(ROOT / "MIGRATION_MAP.md") if dest in refs}
    require(len(mapped) == 38 and refs - mapped == {(SKILL / "references/implementation/system-design.md").resolve()}, "Incomplete migration map")
    print(f"Validated {m['files']} SHA-256 hashes, {len(entries)} skill, {len(refs)} references ({len(mapped)} migrated), {count} local links.")
    return m

def build_zip(m, destination):
    prefix = f"roblox-engineering-skills-v{m['version']}"
    destination = Path(destination).resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    names = sorted([*m["sha256"], "MANIFEST.json"])
    with ZipFile(destination, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name in names:
            archive.write(ROOT / name, f"{prefix}/{name}")
    with ZipFile(destination) as archive:
        require(archive.testzip() is None, "Corrupt ZIP")
        require(set(archive.namelist()) == {f"{prefix}/{name}" for name in names}, "ZIP content mismatch")
        for name in names:
            require(hashlib.sha256(archive.read(f"{prefix}/{name}")).digest() ==
                    hashlib.sha256((ROOT / name).read_bytes()).digest(), f"ZIP byte mismatch: {name}")
    print(f"Verified ZIP: {destination.name} ({len(names)} files)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip", metavar="PATH")
    args = parser.parse_args()
    manifest = validate()
    if args.zip:
        build_zip(manifest, args.zip)
