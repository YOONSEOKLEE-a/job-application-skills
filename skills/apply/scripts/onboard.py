"""Create missing private files only. Never open source documents or send data."""
import argparse
import os
from pathlib import Path
import shutil

FILES = {
    "지원자_통합프로필.md": """# 지원자 통합프로필

| 항목 | 확인된 내용 | 근거 파일·쪽 | 확인 필요 |
|---|---|---|---|
""" + "".join(f"| {field} | | | |\n" for field in (
        "이름·연락처", "학력·전공·학점", "경력·인턴", "자격·어학", "수상·장학",
        "연구·논문", "교육·활동", "해외 경험", "희망 직무·입사 가능일")),
    "01_경험_마스터/직무별_우선순위.md": """# 직무별 경험 우선순위

| 직무 | 순위 | 경험 | 선택 근거 | 사용자 확인 |
|---|---|---|---|---|
""",
    "01_경험_마스터/경험목록.md": """# 경험 목록

| 기간 | 경험 | 본인 역할과 행동 | 결과 | 근거 파일·쪽 |
|---|---|---|---|---|
""",
    "지원서_업로드/업로드_파일_매핑.md": """# 증빙 파일 매핑

| 구분 | 원본 경로 | 버전·발급일 | 사용처 | 확인 상태 |
|---|---|---|---|---|
""",
    "설정_점검.md": """# 초기 설정

- [ ] 원본 자료 검토 및 프로필 대조
- [ ] 경험 및 희망 직무 확인
- [ ] 첨부파일 버전 확인
- [ ] EgoLite 실제 연결 확인
- [ ] 공고 읽기 점검

확인할 사항과 다음 단계
""",
}


def initialize(root):
    root = root.expanduser().resolve()
    if any((p / ".git").exists() for p in (root, *root.parents)):
        raise SystemExit("Git 저장소 밖의 개인 폴더를 선택하세요.")
    paths = [root / name for name in (*FILES, "원본자료", "_workspace")]
    for path in paths:
        if path.resolve() != path or path.is_symlink():
            raise SystemExit(f"연결된 경로 확인 필요: {path}")
    for folder in ("원본자료", "_workspace", "01_경험_마스터", "지원서_업로드"):
        (root / folder).mkdir(parents=True, exist_ok=True)
    for name, body in FILES.items():
        path = root / name
        if path.is_file():
            print("유지", name)
            continue
        with path.open("x", encoding="utf-8") as stream:
            stream.write(body)
        print("생성", name)
    return root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.home() / "JobApplications")
    args = parser.parse_args()
    print("개인 폴더", initialize(args.root))
    skills = [Path.home() / ".agents/skills",
              Path(os.getenv("CODEX_HOME") or Path.home() / ".codex") / "skills"]
    for name in ("ego-browser", "tailored-jasoseo"):
        found = any((s / name / "SKILL.md").is_file() for s in skills)
        print(name, "스킬 파일 발견" if found else "기본 경로에서 찾지 못함")
    print("ego-browser CLI", shutil.which("ego-browser") or "PATH에서 찾지 못함")
    print("자료 검토 및 실제 브라우저 연결은 별도 확인 필요")
