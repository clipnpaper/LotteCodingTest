# =====================================================================
#  [BOJ 2212] 센서 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/2212
# =====================================================================

def solution(sensors, k):
    points = sorted(sensors)
    gaps = sorted(b - a for a, b in zip(points, points[1:]))  # 인접 간격
    keep = max(0, len(points) - k)  # 남기는 간격의 수
    return sum(gaps[:keep])
