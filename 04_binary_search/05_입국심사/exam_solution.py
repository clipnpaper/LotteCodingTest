# =====================================================================
#  [PGS 43238] 입국심사 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43238
# =====================================================================

def solution(n, times):
    lo, hi = 1, min(times) * n

    while lo < hi:
        mid = (lo + hi) // 2
        people = sum(mid // t for t in times)
        if people >= n:
            hi = mid
        else:
            lo = mid + 1

    return lo
