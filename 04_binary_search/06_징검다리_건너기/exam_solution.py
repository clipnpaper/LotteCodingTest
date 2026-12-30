# =====================================================================
#  [PGS 64062] 징검다리 건너기 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/64062
# =====================================================================

# [흐름도]
#   [이분 탐색] 건널 수 있는 인원 x
#      ┌▶ mid = 올림 중간값
#      │   ◇ can_cross(mid)? ├ 예   : lo = mid
#      │                     └ 아니오: hi = mid-1
#      └── lo < hi 동안
#      ▼
#   [답] lo
#
#   can_cross(x): x 보다 작은 돌이 k 개 연속이면 False

def solution(stones, k):
    # x 번째 사람이 건널 수 있는지 판정
    def can_cross(x):
        # 연속으로 못 밟는 돌 수
        gap = 0
        # 돌을 순서대로
        for s in stones:
            # 앞의 x-1 명이 지나가며 이미 0 이 된 돌
            if s < x:
                # 빈 구간이 늘어난다
                gap += 1
                # 한 번에 뛸 수 있는 거리를 넘으면
                if gap >= k:
                    # 건널 수 없다
                    return False
            else:
                # 밟을 수 있는 돌을 만나면 다시 0
                gap = 0
        # 끝까지 통과
        return True

    # 인원 범위
    lo, hi = 1, max(stones)
    # 후보가 남은 동안
    while lo < hi:
        # 올림해야 lo = mid 에서 멈추지 않는다
        mid = (lo + hi + 1) // 2
        # mid 명까지 가능한가
        if can_cross(mid):
            # 더 많은 인원 시도
            lo = mid
        else:
            # 인원을 줄인다
            hi = mid - 1
    # 최대 인원
    return lo
