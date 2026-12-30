"""채점 도구.

python check.py 1 3      1번 분야 3번 문제의 exam.py 채점
python check.py 1 3 -s   exam_skeleton.py 채점
python check.py 1 3 -a   exam_solution.py 채점
python check.py 1        1번 분야 전체
python check.py          전체 문제
"""
import copy
import importlib.util
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT = 10  # 문제 하나당 제한 시간(초)


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def judge(path):
    """파일 하나를 채점한다. 모두 통과하면 종료 코드 0."""
    source = path.read_text(encoding="utf-8")
    code_only = "\n".join(line.split("#")[0] for line in source.split("\n"))
    left = sorted(set(map(int, re.findall(r"\b__(\d+)__\b", code_only))))
    if left:
        print("  아직 비어 있는 칸 : " + ", ".join(f"__{n}__" for n in left))
        return 1
    try:
        solution = load(path).solution
        cases = load(path.parent / "cases.py").CASES
    except Exception:
        traceback.print_exc()
        return 1

    passed = 0
    for i, (args, expected) in enumerate(cases, 1):
        start = time.perf_counter()
        try:
            result = solution(*copy.deepcopy(args))
        except Exception as e:
            line = traceback.extract_tb(e.__traceback__)[-1].lineno
            print(f"  [오류] 케이스 {i}: {type(e).__name__}: {e} ({path.name} {line}번째 줄)")
            continue
        ms = (time.perf_counter() - start) * 1000
        if result == expected:
            passed += 1
            print(f"  [통과] 케이스 {i} ({ms:.1f}ms)")
        else:
            print(f"  [실패] 케이스 {i}\n         입력 : {short(args)}\n"
                  f"         기대 : {short(expected)}\n         결과 : {short(result)}")
    print(f"  결과 : {passed} / {len(cases)} 통과")
    return 0 if passed == len(cases) else 1


def short(value):
    text = repr(value)
    return text if len(text) <= 200 else text[:200] + " ..."


def find(numbers):
    """[분야 번호, 문제 번호] 에 맞는 문제 폴더 목록"""
    folders = []
    for folder in sorted(ROOT.glob("0*_*/*_*")):
        if not (folder / "cases.py").exists():
            continue
        keys = [int(folder.parent.name.split("_")[0]), int(folder.name.split("_")[0])]
        if keys[: len(numbers)] == numbers:
            folders.append(folder)
    return folders


def main():
    args = sys.argv[1:]
    name = "exam.py"
    if "-s" in args:
        name = "exam_skeleton.py"
    elif "-a" in args:
        name = "exam_solution.py"
    numbers = [a for a in args if a not in ("-s", "-a")]
    if len(numbers) > 2 or not all(n.isdigit() for n in numbers):
        raise SystemExit(__doc__)
    folders = find([int(n) for n in numbers])
    if not folders:
        raise SystemExit("해당하는 문제가 없습니다.")

    total = 0
    for folder in folders:
        label = f"{folder.parent.name}/{folder.name}"
        try:
            done = subprocess.run(
                [sys.executable, "-X", "utf8", __file__, "--judge", str(folder / name)],
                capture_output=True, encoding="utf-8", errors="replace", timeout=TIMEOUT,
            )
            output, ok = done.stdout + done.stderr, done.returncode == 0
        except subprocess.TimeoutExpired:
            output, ok = f"  [시간 초과] {TIMEOUT}초를 넘었습니다.\n", False
        total += ok
        if len(folders) == 1:
            print(f"{label} ({name})\n{output}", end="")
        else:
            print(f"{'[통과]' if ok else '[미완]'} {label}")
    if len(folders) > 1:
        print(f"\n통과한 문제 : {total} / {len(folders)} ({name})")
    raise SystemExit(0 if total == len(folders) else 1)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    if sys.argv[1:2] == ["--judge"]:
        raise SystemExit(judge(Path(sys.argv[2])))
    main()
