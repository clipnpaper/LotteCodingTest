# =====================================================================
#  [PGS 43238] 입국심사 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/43238
# =====================================================================

# [흐름도]
#   [범위] 시간 1 ~ min(times) * n
#      ▼
#   ┌▶ mid 분 동안 처리 가능한 인원 = 합(mid // t)
#   │   ◇ 인원 >= n ? ├ 예   : hi = mid
#   │                 └ 아니오: lo = mid+1
#   └──── lo < hi 동안
#      ▼
#   [답] lo

def solution(n, times):
    # 상한은 가장 빠른 심사관 혼자 처리하는 시간
    lo, hi = 1, min(times) * n

    # 후보가 둘 이상인 동안
    while lo < hi:
        # 시험할 총 시간
        mid = (lo + hi) // 2
        # 심사관은 동시에 일하므로 각자의 처리 인원을 더한다
        people = sum(mid // t for t in times)
        # n 명 이상 처리 가능
        if people >= n:
            # 시간을 줄여 본다 (mid 포함)
            hi = mid
        else:
            # 시간이 부족하다
            lo = mid + 1

    # 최소 시간
    return lo
