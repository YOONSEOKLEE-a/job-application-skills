"""Initialize private writing templates without overwriting existing notes."""
import argparse
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[1] / "assets" / "templates"


def initialize(root):
    root = root.expanduser().resolve()
    if any((p / ".git").exists() for p in (root, *root.parents)):
        raise SystemExit("Git 저장소 밖의 개인 폴더를 선택하세요.")
    data = root / "자소서"
    sources = sorted(TEMPLATES.glob("*.md"))
    if not sources:
        raise SystemExit("설치 폴더의 assets/templates를 확인하세요.")
    for path in [data, root / "원본자료", *(data / s.name for s in sources)]:
        if path.resolve() != path or path.is_symlink():
            raise SystemExit(f"연결된 경로 확인 필요: {path}")
    (root / "원본자료").mkdir(parents=True, exist_ok=True)
    data.mkdir(exist_ok=True)
    for src in sources:
        dest = data / src.name
        if dest.is_file():
            print("유지", src.name)
            continue
        body = src.read_text(encoding="utf-8")
        with dest.open("x", encoding="utf-8") as stream:
            stream.write(body)
        print("생성", src.name)
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.home() / "JobApplications")
    print("자소서 자료 폴더", initialize(parser.parse_args().root))
