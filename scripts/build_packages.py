"""Build the shared Skill ZIP and the WorkBuddy plugin from local source."""

from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/sanbao-china-home-eldercare")
SKILL_FILES = (
    "SKILL.md",
    "references/agents/china-home-eldercare.md",
    "references/market-transfer.md",
    "references/commercial-feasibility.md",
    "references/shanghai-example.md",
)
LICENSE_FILES = ("LICENSE", "NOTICE.md")
WORKBUDDY_FILES = (
    ".codebuddy-plugin/plugin.json",
    "agents/sanbao-china-home-eldercare.md",
    "README.md",
    *LICENSE_FILES,
)


def archive(path: Path, files: dict[str, Path]) -> str:
    with ZipFile(path, "w", compression=ZIP_DEFLATED, compresslevel=9) as output:
        for name, source in sorted(files.items()):
            file = ROOT / source
            if file.resolve() != file or not file.is_file():
                raise ValueError(f"构建源文件不存在或是符号链接：{source}")
            info = ZipInfo(name, date_time=(2024, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            output.writestr(info, file.read_bytes())
    return sha256(path.read_bytes()).hexdigest()


def build(destination: Path) -> dict[str, str]:
    destination.mkdir(parents=True, exist_ok=True)
    workbuddy = {name: Path(name) for name in WORKBUDDY_FILES}
    workbuddy.update({(SKILL / name).as_posix(): SKILL / name for name in SKILL_FILES})
    packages = {
        "sanbao-china-home-eldercare.zip": {
            **{name: SKILL / name for name in SKILL_FILES},
            **{name: Path(name) for name in LICENSE_FILES},
        },
        "SanbaoHomeEldercare-WorkBuddy.zip": workbuddy,
    }
    checksums = {name: archive(destination / name, entries) for name, entries in packages.items()}
    (destination / "SHA256SUMS").write_text(
        "".join(f"{digest}  {name}\n" for name, digest in sorted(checksums.items())), encoding="utf-8",
    )
    return checksums


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    for name in build(args.output):
        print(args.output / name)
