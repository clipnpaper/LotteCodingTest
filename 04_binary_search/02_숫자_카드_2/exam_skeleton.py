# =====================================================================
#  [BOJ 10816] 숫자 카드 2 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/10816
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 4 2 -s
# =====================================================================

from bisect import bisect_left, bisect_right


def solution(cards, queries):
    cards = sorted(cards)
    answer = []
    for q in queries:
        # TODO ① : q 가 처음 들어갈 위치
        left = __1__
        # TODO ② : q 가 마지막으로 들어갈 위치
        right = __2__
        # TODO ③ : 두 위치 사이의 길이
        answer.append(__3__)
    return answer
