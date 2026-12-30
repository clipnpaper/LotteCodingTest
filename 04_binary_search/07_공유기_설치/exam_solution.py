# =====================================================================
#  [BOJ 2110] 공유기 설치 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/2110
# =====================================================================

def solution(houses, c):
    houses = sorted(houses)

    def installable(d):
        count, last = 1, houses[0]  # 첫 집에는 무조건 설치
        for h in houses[1:]:
            if h - last >= d:
                count += 1
                last = h
        return count

    lo, hi = 1, houses[-1] - houses[0]
    answer = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if installable(mid) >= c:
            answer = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return answer
