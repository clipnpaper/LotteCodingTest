# =====================================================================
#  [BOJ 12015] 가장 긴 증가하는 부분 수열 2 - 정답 코드
#  난이도 : 백준 골드 2
#  https://www.acmicpc.net/problem/12015
# =====================================================================

from bisect import bisect_left


def solution(arr):
    tails = []  # 항상 오름차순이 유지된다

    for x in arr:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x  # 더 작은 끝값으로 교체해 가능성을 넓힌다

    return len(tails)
