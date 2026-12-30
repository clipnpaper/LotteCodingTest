# =====================================================================
#  [BOJ 1300] K번째 수 - 정답 코드
#  난이도 : 백준 골드 1
#  https://www.acmicpc.net/problem/1300
# =====================================================================

def solution(N, k):
    lo, hi = 1, k

    while lo < hi:
        mid = (lo + hi) // 2
        # mid 이하인 수의 개수 : 행별로 세어 합산
        count = sum(min(mid // i, N) for i in range(1, N + 1))
        if count >= k:
            hi = mid
        else:
            lo = mid + 1

    return lo
