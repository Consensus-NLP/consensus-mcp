"""Build the ZIP files in skills/downloads/ from the skill folders.

Run after editing a skill:   python scripts/build_skill_downloads.py
Check they are up to date:   python scripts/build_skill_downloads.py --check
"""

import io
import sys
import zipfile
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"
OUT = SKILLS / "downloads"
# Files that sit beside SKILL.md in the repo but don't belong in its ZIP.
OTHER_VERSIONS = {"chatgpt.md", "prompt.txt"}


def make_zip(files: dict[str, bytes]) -> bytes:
    """Return a reproducible ZIP: fixed dates, sorted names, readable files."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            archive.writestr(info, data)  # stored, so output doesn't vary by zlib
    return buffer.getvalue()


def build() -> dict[str, bytes]:
    zips = {}
    for skill in sorted(p.parent for p in SKILLS.glob("*/SKILL.md")):
        name = skill.name
        files = {
            f"{name}/{p.relative_to(skill).as_posix()}": p.read_bytes()
            for p in skill.rglob("*")
            if p.is_file() and p.name not in OTHER_VERSIONS and not p.name.startswith(".")
        }
        chatgpt = skill / "chatgpt.md"
        if chatgpt.exists():
            zips[f"{name}-claude.zip"] = make_zip(files)
            zips[f"{name}-chatgpt.zip"] = make_zip({f"{name}/SKILL.md": chatgpt.read_bytes()})
        else:
            zips[f"{name}.zip"] = make_zip(files)
    return zips


def main() -> int:
    zips = build()
    if "--check" in sys.argv:
        current = {p.name: p.read_bytes() for p in OUT.glob("*.zip")}
        if current != zips:
            print("skills/downloads is out of date. Run: python scripts/build_skill_downloads.py")
            return 1
        print(f"{len(zips)} downloads are up to date.")
        return 0
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.zip"):
        old.unlink()
    for name, data in zips.items():
        (OUT / name).write_bytes(data)
        print(f"skills/downloads/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
