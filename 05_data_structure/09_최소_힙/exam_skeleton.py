# =====================================================================
#  [BOJ 1927] 최소 힙 - 빈칸 채우기 (2칸)
#  https://www.acmicpc.net/problem/1927
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 5 9 -s
# =====================================================================

import heapq


def solution(ops):
    heap = []
    answer = []
    for x in ops:
        if x == 0:
            # TODO ① : 빈 힙 처리까지 한 식
            answer.append(__1__)
        else:
            # TODO ② : 힙에 삽입
            __2__
    return answer
