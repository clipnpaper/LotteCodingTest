"""루트에서도 알고리즘 채점을 실행하기 위한 연결 파일. 사용법은 algorithm/check.py 와 같습니다."""
import runpy
import sys
from pathlib import Path

target = Path(__file__).resolve().parent / "algorithm" / "check.py"
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
