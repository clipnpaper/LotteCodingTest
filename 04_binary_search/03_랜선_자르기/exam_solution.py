# =====================================================================
#  [BOJ 1654] 랜선 자르기 - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/1654
# =====================================================================

def solution(cables, n):
    lo, hi = 1, max(cables)
    answer = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        count = sum(c // mid for c in cables)
        if count >= n:
            answer = mid  # 가능하니 기록하고 더 길게 시도
            lo = mid + 1
        else:
            hi = mid - 1  # 너무 길다

    return answer
