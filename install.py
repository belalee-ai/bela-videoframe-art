#!/usr/bin/env python3
"""Install Bela VideoFrame Art for Codex, Claude Code, or both."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path


SKILL_NAME = "bela-videoframe-art"
REPO_DIR = Path(__file__).resolve().parent
SOURCE_DIR = REPO_DIR / SKILL_NAME


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="把 Bela VideoFrame Art 安装到 Codex、Claude Code，或两边都装。"
    )
    parser.add_argument(
        "--target",
        choices=("codex", "claude", "both"),
        default="both",
        help="安装目标；默认 both。",
    )
    parser.add_argument(
        "--replace",
        action="store_true",
        help="更新已有安装。旧版本会先改名备份，不会直接删除。",
    )
    parser.add_argument(
        "--claude-project",
        type=Path,
        help="把 Claude Skill 装进指定项目的 .claude/skills，而不是个人目录。",
    )
    parser.add_argument("--codex-home", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--claude-home", type=Path, help=argparse.SUPPRESS)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只显示将要安装到哪里，不复制文件。",
    )
    return parser.parse_args()


def codex_destination(args: argparse.Namespace) -> Path:
    if args.codex_home:
        base = args.codex_home.expanduser()
    else:
        base = Path(os.environ.get("CODEX_HOME", "~/.codex")).expanduser()
    return base / "skills" / SKILL_NAME


def claude_destination(args: argparse.Namespace) -> Path:
    if args.claude_project:
        return args.claude_project.expanduser().resolve() / ".claude" / "skills" / SKILL_NAME
    base = args.claude_home.expanduser() if args.claude_home else Path("~/.claude").expanduser()
    return base / "skills" / SKILL_NAME


def copy_filter(_directory: str, names: list[str]) -> set[str]:
    ignored = {"__pycache__", ".DS_Store"}
    ignored.update(name for name in names if name.endswith((".pyc", ".pyo")))
    return ignored.intersection(names)


def next_backup_path(destination: Path) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    candidate = destination.with_name(f"{destination.name}.backup-{stamp}")
    counter = 2
    while candidate.exists():
        candidate = destination.with_name(f"{destination.name}.backup-{stamp}-{counter}")
        counter += 1
    return candidate


def install_one(label: str, destination: Path, replace: bool) -> None:
    destination = destination.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.parent / f".{SKILL_NAME}.installing-{os.getpid()}"

    if staging.exists():
        raise RuntimeError(f"发现未完成的临时目录，请先检查：{staging}")

    shutil.copytree(SOURCE_DIR, staging, ignore=copy_filter)
    if not (staging / "SKILL.md").is_file():
        shutil.rmtree(staging)
        raise RuntimeError("安装包里没有找到 SKILL.md，已停止。")

    backup = None
    try:
        if destination.exists():
            if not replace:
                shutil.rmtree(staging)
                raise FileExistsError(
                    f"{label} 已经装过：{destination}\n"
                    "要更新请重新执行，并加上 --replace。"
                )
            backup = next_backup_path(destination)
            destination.rename(backup)
        staging.rename(destination)
    except Exception:
        if staging.exists():
            shutil.rmtree(staging)
        if backup and backup.exists() and not destination.exists():
            backup.rename(destination)
        raise

    print(f"✓ {label}：{destination}")
    if backup:
        print(f"  旧版本备份：{backup}")


def main() -> int:
    if sys.version_info < (3, 9):
        print("需要 Python 3.9 或更高版本。", file=sys.stderr)
        return 2
    if not (SOURCE_DIR / "SKILL.md").is_file():
        print(f"安装包不完整，没有找到：{SOURCE_DIR / 'SKILL.md'}", file=sys.stderr)
        return 2

    args = parse_args()
    destinations: list[tuple[str, Path]] = []
    if args.target in {"codex", "both"}:
        destinations.append(("Codex", codex_destination(args)))
    if args.target in {"claude", "both"}:
        destinations.append(("Claude Code", claude_destination(args)))

    print("Bela VideoFrame Art 安装位置：")
    for label, destination in destinations:
        print(f"- {label}：{destination.expanduser().resolve()}")

    if args.dry_run:
        print("\n这是预览，没有复制文件。")
        return 0

    existing = [
        f"{label}：{destination.expanduser().resolve()}"
        for label, destination in destinations
        if destination.expanduser().exists()
    ]
    if existing and not args.replace:
        print("\n下面的位置已经有同名 Skill：", file=sys.stderr)
        for item in existing:
            print(f"- {item}", file=sys.stderr)
        print("需要更新时，在原命令末尾加 --replace。旧版本会自动备份。", file=sys.stderr)
        return 1

    print()
    try:
        for label, destination in destinations:
            install_one(label, destination, args.replace)
    except (OSError, RuntimeError) as exc:
        print(f"安装没有完成：{exc}", file=sys.stderr)
        return 1

    print("\n安装完成。重新打开 Codex 或 Claude Code 后即可使用。")
    if args.target in {"codex", "both"}:
        print("Codex：用 $bela-videoframe-art，14 + 视频")
    if args.target in {"claude", "both"}:
        print("Claude Code：/bela-videoframe-art 14 + 视频")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
