# =====================================================================
#  [BOJ 1920] 수 찾기 - 정답 코드
#  https://www.acmicpc.net/problem/1920
# =====================================================================

def solution(A, queries):
    arr = sorted(A)

    def exists(x):
        lo, hi = 0, len(arr) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid] == x:
                return 1
            if arr[mid] < x:
                lo = mid + 1
            else:
                hi = mid - 1
        return 0

    return [exists(q) for q in queries]
