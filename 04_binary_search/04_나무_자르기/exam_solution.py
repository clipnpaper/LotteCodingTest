# =====================================================================
#  [BOJ 2805] 나무 자르기 - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/2805
# =====================================================================

def solution(trees, m):
    lo, hi = 0, max(trees)  # 절단 높이의 범위

    while lo <= hi:
        mid = (lo + hi) // 2
        got = sum(t - mid for t in trees if t > mid)
        if got >= m:
            lo = mid + 1
        else:
            hi = mid - 1

    return hi
