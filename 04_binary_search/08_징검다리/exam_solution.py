# =====================================================================
#  [PGS 43236] 징검다리 - 정답 코드
#  난이도 : 프로그래머스 Lv.4
#  https://school.programmers.co.kr/learn/courses/30/lessons/43236
# =====================================================================

def solution(distance, rocks, n):
    points = sorted(rocks) + [distance]
    lo, hi = 1, distance
    answer = 0

    while lo <= hi:
        mid = (lo + hi) // 2  # 목표 최소 거리
        removed, prev = 0, 0
        for p in points:
            if p - prev < mid:
                removed += 1  # 이 바위는 제거 (prev 유지)
            else:
                prev = p

        if removed <= n:
            answer = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return answer
