# =====================================================================
#  [BOJ 12015] 가장 긴 증가하는 부분 수열 2 - 정답 코드
#  난이도 : 백준 골드 2
#  https://www.acmicpc.net/problem/12015
# =====================================================================

# [흐름도]
#   tails = []
#      ▼
#   ┌▶ 다음 값 x
#   │   i = x 가 들어갈 위치 (이분 탐색)
#   │   ◇ i 가 끝인가? ├ 예   : 뒤에 추가 (길이 +1)
#   │                  └ 아니오: tails[i] = x (끝값을 낮춤)
#   └────
#      ▼
#   [답] len(tails)

# 이분 탐색 위치 찾기
from bisect import bisect_left


def solution(arr):
    # tails[k] : 길이 k+1 인 증가 수열의 마지막 값 중 최소
    tails = []

    # 값을 순서대로
    for x in arr:
        # x 이상인 첫 위치
        i = bisect_left(tails, x)
        # 모든 끝값보다 크다
        if i == len(tails):
            # 가장 긴 수열을 1 늘린다
            tails.append(x)
        else:
            # 같은 길이를 더 작은 값으로 끝낼 수 있다
            tails[i] = x

    # 최장 길이
    return len(tails)
