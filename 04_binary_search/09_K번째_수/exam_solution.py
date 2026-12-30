# =====================================================================
#  [BOJ 1300] K번째 수 - 정답 코드
#  난이도 : 백준 골드 1
#  https://www.acmicpc.net/problem/1300
# =====================================================================

# [흐름도]
#   [범위] 값 1 ~ k
#      ▼
#   ┌▶ mid 이하인 수의 개수 = 합( min(mid//i, N) )
#   │   ◇ 개수 >= k ? ├ 예   : hi = mid
#   │                 └ 아니오: lo = mid+1
#   └──── lo < hi 동안
#      ▼
#   [답] lo

def solution(N, k):
    # k 번째 수는 k 이하
    lo, hi = 1, k

    # 후보가 둘 이상인 동안
    while lo < hi:
        # 시험할 값
        mid = (lo + hi) // 2
        # i 단에서 mid 이하인 것은 mid//i 개 (최대 N개)
        count = sum(min(mid // i, N) for i in range(1, N + 1))
        # mid 이하가 k 개 이상이면
        if count >= k:
            # 정답은 mid 이하
            hi = mid
        else:
            # 정답은 mid 초과
            lo = mid + 1

    # 조건을 만족하는 가장 작은 값 = k번째 수
    return lo
