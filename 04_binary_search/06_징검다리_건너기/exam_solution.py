# =====================================================================
#  [PGS 64062] 징검다리 건너기 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/64062
# =====================================================================

def solution(stones, k):
    def can_cross(x):  # x 번째 사람까지 건널 수 있는가
        gap = 0  # 연속으로 못 밟는 돌의 수
        for s in stones:
            if s < x:
                gap += 1
                if gap >= k:
                    return False
            else:
                gap = 0
        return True

    lo, hi = 1, max(stones)
    while lo < hi:
        mid = (lo + hi + 1) // 2  # 상한을 찾을 때는 올림해야 무한 루프가 없다
        if can_cross(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
