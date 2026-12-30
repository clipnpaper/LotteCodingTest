# =====================================================================
#  [BOJ 2467] 용액 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/2467
# =====================================================================

# [흐름도]
#   ┌▶ 용액 x = values[i]
#   │   -x 가 들어갈 위치 j 를 이분 탐색
#   │   후보 j-1, j 와의 합 절댓값이 최소면 저장
#   └──── 다음 i
#      ▼
#   [답] 저장된 두 값

# 정렬된 리스트에서 위치를 찾는 함수
from bisect import bisect_left


def solution(values):
    # 용액 수
    n = len(values)
    # 가장 작은 |합|
    best = float("inf")
    # 그때의 두 용액
    answer = []

    # 왼쪽 용액을 하나씩 고정
    for i in range(n - 1):
        # 고정한 값
        x = values[i]
        # 합이 0 이 되려면 -x 가 필요하다
        j = bisect_left(values, -x, i + 1)
        # -x 에 가장 가까운 값은 이 두 자리 중 하나
        for k in (j - 1, j):
            # i 보다 뒤이고 범위 안이며 더 0 에 가까우면
            if i < k < n and abs(x + values[k]) < best:
                # 최솟값 갱신
                best = abs(x + values[k])
                # 두 용액 저장 (오름차순)
                answer = [x, values[k]]

    # 합이 0 에 가장 가까운 쌍
    return answer
