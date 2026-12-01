"""Dựng khung repo cho một dự án design-on-Subframe từ template của skill init-subframe-project.

Cách dùng:
    python scaffold.py --target <thư mục repo> --app-name "Tên app" \
        --summary "mô tả một câu" --stack tauri-react|web-react|undecided \
        [--subframe-project "Tên project Subframe"] [--date YYYY-MM-DD] [--dry-run]

Chép template/common rồi template/stacks/<stack> vào thư mục đích, thay placeholder
{{APP_NAME}} {{APP_SUMMARY}} {{STACK}} {{SUBFRAME_PROJECT}} {{DATE}} {{DATE_VN}}.
Quy ước tên trong template: đoạn đường dẫn bắt đầu bằng "dot-" thành "." (dot-claude → .claude),
đuôi ".tmpl" bị bỏ (CLAUDE.md.tmpl → CLAUDE.md). Thư mục trong stacks/<stack>/dirs.txt được
tạo kèm .gitkeep. File đã có ở đích thì giữ nguyên, không ghi đè; script in danh sách file bỏ qua.
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "template"

STACKS = {
    "tauri-react": "app desktop viết bằng Tauri + React + TypeScript",
    "web-react": "web app viết bằng React + TypeScript, build bằng Vite",
    "undecided": "stack chưa chốt, component Subframe là React + Tailwind",
}

PLACEHOLDER = re.compile(r"\{\{[A-Z_]+\}\}")


def dest_rel(rel: Path) -> Path:
    parts = ["." + p[4:] if p.startswith("dot-") else p for p in rel.parts]
    if parts[-1].endswith(".tmpl"):
        parts[-1] = parts[-1][: -len(".tmpl")]
    return Path(*parts)


def collect(stack: str) -> dict[Path, Path]:
    """Trả về {đường dẫn tương đối ở đích: file nguồn}; stack đè lên common."""
    files: dict[Path, Path] = {}
    roots = [TEMPLATE / "common", TEMPLATE / "stacks" / stack]
    for root in roots:
        for src in sorted(root.rglob("*")):
            if src.is_file() and not (root.name == stack and src.name == "dirs.txt" and src.parent == root):
                files[dest_rel(src.relative_to(root))] = src
    return files


def render(text: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    left = PLACEHOLDER.findall(text)
    if left:
        sys.exit(f"Template còn placeholder chưa thay: {sorted(set(left))}")
    return text


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--target", required=True)
    ap.add_argument("--app-name", required=True)
    ap.add_argument("--summary", required=True, help="Mô tả một câu, không có dấu chấm cuối")
    ap.add_argument("--stack", required=True, choices=sorted(STACKS))
    ap.add_argument("--subframe-project", default="(chưa có, điền khi tạo project)")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        sys.exit(f"Không có thư mục đích: {target}")
    date = dt.date.fromisoformat(args.date)
    values = {
        "APP_NAME": args.app_name.strip(),
        "APP_SUMMARY": args.summary.strip().rstrip("."),
        "STACK": STACKS[args.stack],
        "SUBFRAME_PROJECT": args.subframe_project.strip(),
        "DATE": date.isoformat(),
        "DATE_VN": date.strftime("%d/%m/%Y"),
    }

    created, skipped = [], []
    for rel, src in collect(args.stack).items():
        dest = target / rel
        if dest.exists():
            skipped.append(rel)
            continue
        created.append(rel)
        if not args.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(render(src.read_text(encoding="utf-8"), values), encoding="utf-8", newline="\n")

    dirs_file = TEMPLATE / "stacks" / args.stack / "dirs.txt"
    for line in dirs_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = target / line.strip()
        if d.is_dir() and any(d.iterdir()):
            continue
        rel = Path(line.strip()) / ".gitkeep"
        created.append(rel)
        if not args.dry_run:
            d.mkdir(parents=True, exist_ok=True)
            (d / ".gitkeep").touch()

    mode = " (dry-run, chưa ghi gì)" if args.dry_run else ""
    print(f"Thư mục đích: {target}{mode}")
    print(f"Tạo mới: {len(created)} file")
    for rel in sorted(created):
        print(f"  + {rel.as_posix()}")
    print(f"Bỏ qua vì đã có: {len(skipped)} file")
    for rel in sorted(skipped):
        print(f"  = {rel.as_posix()}")


if __name__ == "__main__":
    main()
