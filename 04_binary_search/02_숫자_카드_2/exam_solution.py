# =====================================================================
#  [BOJ 10816] 숫자 카드 2 - 정답 코드
#  https://www.acmicpc.net/problem/10816
# =====================================================================

from bisect import bisect_left, bisect_right


def solution(cards, queries):
    cards = sorted(cards)
    answer = []
    for q in queries:
        left = bisect_left(cards, q)
        right = bisect_right(cards, q)
        answer.append(right - left)
    return answer
