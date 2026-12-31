# =====================================================================
#  [BOJ 1654] 랜선 자르기 - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/1654
# =====================================================================

# [흐름도]
#   [범위] 1 ~ 가장 긴 랜선
#      ▼
#   ┌▶ mid 길이로 자르면 몇 개?
#   │   ◇ 개수 >= n ? ├ 예   : 답 기록, 더 길게 (lo = mid+1)
#   │                 └ 아니오: 더 짧게 (hi = mid-1)
#   └──── lo <= hi 동안
#      ▼
#   [답] answer

def solution(cables, n):
    # 잘라낼 길이의 범위
    lo, hi = 1, max(cables)
    # 가능한 길이 중 최댓값
    answer = 0

    # 범위가 남은 동안
    while lo <= hi:
        # 가운데 길이를 시험
        mid = (lo + hi) // 2
        # 각 랜선에서 나오는 조각 수의 합
        count = sum(c // mid for c in cables)
        # 필요한 개수를 채우면
        if count >= n:
            # 일단 기록
            answer = mid
            # 더 긴 길이에 도전
            lo = mid + 1
        else:
            # 조각이 모자라니 더 짧게
            hi = mid - 1

    # 최대 길이
    return answer
